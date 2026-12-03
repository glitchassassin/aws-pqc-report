# Amazon S3 Transfer Acceleration

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — covered by S3's endpoint-wide hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) documentation (all S3 endpoints except Multi-Region Access Points).
- **GovCloud / FIPS:** Amazon S3 Transfer Acceleration is not available in AWS GovCloud (US).

## Documentation

- **Primary AWS Documentation:** [Amazon S3 Transfer Acceleration Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3.html)
- **PQC Documentation:**
  - [Using hybrid post-quantum TLS with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryptionInTransit.PQ-TLS.html)
  - [Amazon S3 in AWS GovCloud (US)](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-s3.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
