# Amazon S3 Transfer Acceleration

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** ⭐ Yes — Routes S3 uploads through Amazon CloudFront edge locations, inheriting CloudFront hybrid PQ-TLS (`SecP384r1MLKEM1024`, `X25519MLKEM768`).
- **GovCloud / FIPS:** Not available in AWS GovCloud (US).

## Documentation

- **Primary AWS Documentation:** [Amazon S3 Transfer Acceleration Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
