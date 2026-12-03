# Amazon Simple Storage Service (S3)

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** ⭐ Yes — Regional S3 and PrivateLink interface endpoints support hybrid PQ-TLS (`SecP384r1MLKEM1024`, `X25519MLKEM768`, `SecP256r1MLKEM768`) and `AES-256` encryption at rest (`SSE-S3`/`SSE-KMS`); Multi-Region Access Points are excluded.
- **GovCloud / FIPS:** Verify FIPS endpoint hybrid PQ-TLS availability in AWS GovCloud (US) Regions; CloudTrail `tlsDetails.keyExchange` logs negotiated PQ groups.

## Documentation

- **Primary AWS Documentation:** [Amazon Simple Storage Service (S3) Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3.html)
- **PQC Documentation:**
  - [Protecting data in transit in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-best-practices.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
