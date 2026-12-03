# AWS Payment Cryptography

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — API endpoints support hybrid `ML-KEM` PQ-TLS for transport, while payment key operations remain classical symmetric/asymmetric payment standards (TDES/AES/RSA).
- **GovCloud / FIPS:** Not available in AWS GovCloud (US); verify FIPS endpoint PQ-TLS support in commercial Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Payment Cryptography Documentation](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_paymentcryptography](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_paymentcryptography.html)
- **PQC Documentation:**
  - [Data protection in AWS Payment Cryptography](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/data-protection.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
