# AWS SDKs and Tools

- **Score:** 3 — Supports PQC
- **Category:** Developer Tools
- **CNSA 2.0 Alignment:** No — `pqtls-details.html` documents hybrid PQ-TLS across specific SDK/runtime combinations (Java 2.x CRT, Go 1.24+, Node.js 22.20+/24.9+, Python/OpenSSL 3.5+, Rust/AWS-LC) without establishing `ML-KEM-1024` across all SDKs.
- **GovCloud / FIPS:** Support varies by OS, runtime, HTTP client, and whether AWS-LC FIPS 3.0+ is used.

## Documentation

- **Primary AWS Documentation:** [AWS SDKs and Tools Documentation](https://docs.aws.amazon.com/sdkref/latest/guide/overview.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:**
  - [Post-quantum TLS support in AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)
  - [Make post-quantum cryptography updates routine with AWS-LC](https://aws.amazon.com/blogs/security/make-post-quantum-cryptography-updates-routine-with-aws-lc/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
