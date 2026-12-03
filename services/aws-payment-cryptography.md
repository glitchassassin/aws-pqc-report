# AWS Payment Cryptography

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — service API endpoints support hybrid ML-KEM PQ-TLS (exact group undocumented), while payment cryptographic keys remain classical payment standards.
- **GovCloud / FIPS:** Unresolved AWS doc conflict: the AWS readiness table lists commercial and AWS GovCloud (US) FIPS/non-FIPS endpoints, whereas the AWS General Reference endpoint page omits GovCloud.

## Documentation

- **Primary AWS Documentation:** [AWS Payment Cryptography Documentation](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/what-is.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_paymentcryptography](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_paymentcryptography.html)
- **PQC Documentation:**
  - [Data protection in AWS Payment Cryptography](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/data-protection.html)
  - [AWS Payment Cryptography endpoints](https://docs.aws.amazon.com/general/latest/gr/payment-cryptography.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
