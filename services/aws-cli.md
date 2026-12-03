# AWS Command Line Interface (AWS CLI)

- **Score:** 3 — Supports PQC
- **Category:** Developer Tools
- **CNSA 2.0 Alignment:** No — Linux installer v2.34.54+ bundles OpenSSL 3.5.6 and prefers hybrid PQ-TLS (macOS/Windows paths depend on Homebrew/OS TLS stacks); exact negotiation depends on the target endpoint.
- **GovCloud / FIPS:** Client-side negotiation requires AWS CLI v2.34.54+ (Linux installer) or OpenSSL 3.5+.

## Documentation

- **Primary AWS Documentation:** [AWS Command Line Interface (AWS CLI) Documentation](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:**
  - [Post-quantum TLS support in AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/pqtls-details.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
