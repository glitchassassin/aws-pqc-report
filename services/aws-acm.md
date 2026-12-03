# AWS Certificate Manager (ACM)

- **Score:** 5 — Does not support PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — ACM public/managed certificates support RSA and ECDSA only (`ML-DSA` certificates are issued via AWS Private CA). Note: ACM's service API endpoint supports hybrid PQ-TLS.
- **GovCloud / FIPS:** ACM API endpoints support hybrid PQ-TLS on standard commercial endpoints; use AWS Private CA for ML-DSA private certificates.

## Documentation

- **Primary AWS Documentation:** [AWS Certificate Manager (ACM) Documentation](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_certificatemanager](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_certificatemanager.html)
- **PQC Documentation:**
  - [Post-quantum TLS for AWS Certificate Manager API endpoints](https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
