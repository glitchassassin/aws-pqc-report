# AWS Secrets Manager

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — API endpoints negotiate `X25519MLKEM768` (ML-KEM-768 rather than CNSA 2.0 `ML-KEM-1024`) on non-FIPS endpoints.
- **GovCloud / FIPS:** Hybrid PQ-TLS is documented for non-FIPS endpoints across standard AWS Regions (excluding China Regions); FIPS endpoints and GovCloud FIPS endpoints may lag.

## Documentation

- **Primary AWS Documentation:** [AWS Secrets Manager Documentation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_secretsmanager](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_secretsmanager.html)
- **PQC Documentation:**
  - [Post-quantum TLS in AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_data-protection_pqtls.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
