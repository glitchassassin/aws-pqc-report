# Amazon S3 Tables

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — S3 Tables endpoints document hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) with classical fallback (`AES-256` at rest).
- **GovCloud / FIPS:** Available in both AWS GovCloud (US) Regions with S3 FIPS/non-FIPS hybrid PQ-TLS.

## Documentation

- **Primary AWS Documentation:** [Amazon S3 Tables Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3tables](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3tables.html)
- **PQC Documentation:**
  - [Using hybrid post-quantum TLS with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryptionInTransit.PQ-TLS.html)
  - [Amazon S3 Tables in AWS GovCloud (US)](https://aws.amazon.com/about-aws/whats-new/2026/02/amazon-s3-tables-aws-govcloud-us/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
