#!/usr/bin/env python3
"""Check internal and external Markdown links in the AWS PQC report.

Exits non-zero if any internal link target is missing or if any external URL
returns HTTP 404 (or another permanent client/connection error).
"""

from __future__ import annotations

import concurrent.futures
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict, deque
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
USER_AGENT = (
    "Mozilla/5.0 (compatible; aws-pqc-report-link-checker/1.0; "
    "+https://github.com/glitchassassin/aws-pqc-report)"
)
MAX_WORKERS = 6
PER_HOST_MIN_INTERVAL = 0.05
TIMEOUT_SECONDS = 15
MAX_RETRIES = 3

_host_lock = threading.Lock()
_host_next_allowed: dict[str, float] = {}


def collect_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    readme = root / "README.md"
    if readme.exists():
        files.append(readme)
    services_dir = root / "services"
    if services_dir.is_dir():
        files.extend(sorted(services_dir.glob("*.md")))
    return files


def extract_links(md_files: list[Path]) -> tuple[list[tuple[Path, str]], dict[str, list[Path]]]:
    internal_links: list[tuple[Path, str]] = []
    external_urls: dict[str, list[Path]] = defaultdict(list)

    for path in md_files:
        text = path.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.strip()
            if target.startswith(("http://", "https://")):
                external_urls[target].append(path)
            elif target.startswith(("#", "mailto:")):
                continue
            else:
                internal_links.append((path, target))

    return internal_links, external_urls


def check_internal_links(internal_links: list[tuple[Path, str]]) -> list[str]:
    errors: list[str] = []
    for source_file, target in internal_links:
        rel_target = target.split("#", 1)[0]
        if not rel_target:
            continue
        resolved = (source_file.parent / rel_target).resolve()
        if not resolved.exists():
            rel_src = source_file.relative_to(REPO_ROOT)
            errors.append(f"MISSING FILE: {rel_src} -> {target}")
    return errors


def interleave_by_domain(urls: list[str]) -> list[str]:
    """Round-robin interleave URLs across hostnames to avoid consecutive bursts to one host."""
    buckets: dict[str, deque[str]] = defaultdict(deque)
    for url in sorted(urls):
        host = urllib.parse.urlsplit(url).netloc.lower()
        buckets[host].append(url)

    ordered: list[str] = []
    # Rotate through hosts from largest to smallest bucket each round
    hosts = sorted(buckets.keys(), key=lambda h: (-len(buckets[h]), h))
    while hosts:
        remaining: list[str] = []
        for host in hosts:
            ordered.append(buckets[host].popleft())
            if buckets[host]:
                remaining.append(host)
        hosts = remaining
    return ordered


def wait_for_host_slot(url: str) -> None:
    host = urllib.parse.urlsplit(url).netloc.lower()
    with _host_lock:
        now = time.monotonic()
        scheduled = max(now, _host_next_allowed.get(host, now))
        _host_next_allowed[host] = scheduled + PER_HOST_MIN_INTERVAL
    delay = scheduled - now
    if delay > 0:
        time.sleep(delay)


def probe_url(url: str, method: str) -> tuple[int | None, str]:
    wait_for_host_slot(url)
    req = urllib.request.Request(
        url,
        method=method,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as resp:
            return resp.status, "OK"
    except urllib.error.HTTPError as exc:
        return exc.code, str(exc.reason)
    except Exception as exc:  # noqa: BLE001
        return None, str(exc)


def check_url(url: str) -> tuple[str, int | None, str]:
    for attempt in range(1, MAX_RETRIES + 1):
        status, reason = probe_url(url, "HEAD")
        # Fall back to GET if HEAD is rejected or returns 404/403/405/501 (some CDNs/docs only serve GET)
        if status in (None, 400, 403, 404, 405, 501):
            status, reason = probe_url(url, "GET")

        if status is not None and 200 <= status < 400:
            return url, status, "OK"

        # Retry on rate-limiting, transient 5xx, or network timeouts
        if status in (None, 429, 500, 502, 503, 504) and attempt < MAX_RETRIES:
            time.sleep(1.5 * attempt)
            continue

        return url, status, reason

    return url, None, "Exhausted retries"


def main() -> int:
    md_files = collect_markdown_files(REPO_ROOT)
    internal_links, external_urls = extract_links(md_files)

    print(
        f"Scanning {len(md_files)} Markdown files: "
        f"{len(internal_links)} internal links, {len(external_urls)} unique external URLs."
    )

    internal_errors = check_internal_links(internal_links)
    broken_404: list[tuple[str, int, str, list[Path]]] = []
    other_errors: list[tuple[str, int | None, str, list[Path]]] = []
    warnings: list[tuple[str, int, str, list[Path]]] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        balanced_urls = interleave_by_domain(list(external_urls))
        futures = [executor.submit(check_url, url) for url in balanced_urls]
        for future in concurrent.futures.as_completed(futures):
            url, status, reason = future.result()
            if status is not None and 200 <= status < 400:
                continue
            refs = external_urls[url]
            if status == 404:
                broken_404.append((url, status, reason, refs))
            elif status in (403, 429):
                # Some endpoints block automated user-agents; surface as warning
                warnings.append((url, status, reason, refs))
            else:
                other_errors.append((url, status, reason, refs))

    for err in internal_errors:
        print(f"[ERROR] {err}")

    for url, status, reason, refs in sorted(broken_404):
        ref_list = ", ".join(str(p.relative_to(REPO_ROOT)) for p in refs[:5])
        suffix = f" (+{len(refs) - 5} more)" if len(refs) > 5 else ""
        print(f"[404] {url} ({reason}) — referenced in: {ref_list}{suffix}")

    for url, status, reason, refs in sorted(other_errors):
        ref_list = ", ".join(str(p.relative_to(REPO_ROOT)) for p in refs[:5])
        suffix = f" (+{len(refs) - 5} more)" if len(refs) > 5 else ""
        print(f"[ERROR:{status}] {url} ({reason}) — referenced in: {ref_list}{suffix}")

    for url, status, reason, refs in sorted(warnings):
        ref_list = ", ".join(str(p.relative_to(REPO_ROOT)) for p in refs[:3])
        print(f"[WARN:{status}] {url} ({reason}) — referenced in: {ref_list}")

    print(
        f"\nSummary: {len(internal_errors)} missing internal links, "
        f"{len(broken_404)} HTTP 404 links, "
        f"{len(other_errors)} other errors, "
        f"{len(warnings)} warnings."
    )

    if internal_errors or broken_404 or other_errors:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
