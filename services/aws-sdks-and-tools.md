# AWS SDKs and Tools

- **Score:** 3 — Supports PQC
- **Category:** Developer Tools
- **CNSA 2.0 Alignment:** ⭐ Yes — Modern AWS SDKs (Java 2.x CRT v2.35.11+, Go 1.24+, Node.js 22.20+/24.9+, Python 3.14.6+/OpenSSL 3.5+, Rust/AWS-LC) natively support hybrid PQ-TLS including `X25519MLKEM768` and `SecP384r1MLKEM1024`.
- **GovCloud / FIPS:** AWS-LC FIPS 140-3 validated modules include ML-KEM-512/768/1024 and ML-DSA; Java SDK 2.x CRT enables hybrid PQ-TLS by default in v2.35.11+.

## Documentation

- **Primary AWS Documentation:** [AWS SDKs and Tools Documentation](https://docs.aws.amazon.com/sdkref/latest/guide/overview.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:**
  - [Post-quantum TLS for AWS SDK clients](https://docs.aws.amazon.com/kms/latest/developerguide/two-way-post-quantum-tls.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
