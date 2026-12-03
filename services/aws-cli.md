# AWS Command Line Interface (AWS CLI)

- **Score:** 3 — Supports PQC
- **Category:** Developer Tools
- **CNSA 2.0 Alignment:** No — AWS CLI v2.34.54+ Linux installers bundle OpenSSL 3.5+ with hybrid PQ-TLS (`X25519MLKEM768`) enabled by default for supported endpoints.
- **GovCloud / FIPS:** Hybrid PQ-TLS requires AWS CLI v2.34.54+ (or system OpenSSL 3.5+); negotiation depends on target endpoint support.

## Documentation

- **Primary AWS Documentation:** [AWS Command Line Interface (AWS CLI) Documentation](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:**
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
