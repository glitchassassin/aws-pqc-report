# AWS Security Token Service (STS)

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — service API endpoints support hybrid ML-KEM PQ-TLS (exact groups and global-endpoint parity undocumented) with classical fallback.
- **GovCloud / FIPS:** Hybrid PQ-TLS is documented on both FIPS and non-FIPS endpoints in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Security Token Service (STS) Documentation](https://docs.aws.amazon.com/STS/latest/APIReference/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_iam](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_iam.html)
- **PQC Documentation:**
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
