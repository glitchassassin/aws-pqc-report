# AWS Security Token Service (STS)

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — regional/global STS API endpoints support hybrid PQ-TLS (`ML-KEM-768`) without CNSA 2.0 `ML-KEM-1024` enforcement.
- **GovCloud / FIPS:** Hybrid PQ-TLS is rolled out on commercial STS endpoints; verify FIPS/GovCloud endpoint parity.

## Documentation

- **Primary AWS Documentation:** [AWS Security Token Service (STS) Documentation](https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_iam](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_iam.html)
- **PQC Documentation:**
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
