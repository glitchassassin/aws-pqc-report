# AWS Secrets Manager

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — API endpoints negotiate hybrid ML-KEM-768 (`X25519MLKEM768` documented in CloudTrail) with classical fallback; Secrets Manager Agent (v2.0.0+), Lambda extension (v19+), and EKS ASCP (v2.0.0+) prefer hybrid PQ-TLS.
- **GovCloud / FIPS:** Hybrid PQ-TLS is documented on both FIPS and non-FIPS endpoints in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Secrets Manager Documentation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_secretsmanager](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_secretsmanager.html)
- **PQC Documentation:**
  - [Post-quantum TLS in AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_data-protection_pqtls.html)
  - [AWS Secrets Manager post-quantum TLS announcement](https://aws.amazon.com/about-aws/whats-new/2026/04/aws-secrets-manager-post-quantum-tls/)
  - [Protecting your secrets from tomorrow's quantum risks](https://aws.amazon.com/blogs/security/protecting-your-secrets-from-tomorrows-quantum-risks/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
