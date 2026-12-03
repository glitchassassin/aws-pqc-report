# AWS Certificate Manager (ACM)

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — ACM service API endpoints support hybrid ML-KEM PQ-TLS (exact groups undocumented); ACM public/imported certificates remain classical RSA/ECDSA (use AWS Private CA for ML-DSA).
- **GovCloud / FIPS:** API endpoint hybrid PQ-TLS is documented on FIPS and non-FIPS endpoints in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Certificate Manager (ACM) Documentation](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_certificatemanager](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_certificatemanager.html)
- **PQC Documentation:**
  - [ACM certificate import prerequisites](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate-prerequisites.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
