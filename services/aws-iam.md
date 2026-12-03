# AWS Identity and Access Management (IAM)

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — service API endpoints support hybrid PQ-TLS (`X25519MLKEM768` / `ML-KEM-768`) without CNSA 2.0 `ML-KEM-1024` enforcement.
- **GovCloud / FIPS:** Hybrid PQ-TLS is rolled out on commercial IAM endpoints; verify FIPS/GovCloud endpoint parity.

## Documentation

- **Primary AWS Documentation:** [AWS Identity and Access Management (IAM) Documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_iam](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_iam.html)
- **PQC Documentation:**
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
