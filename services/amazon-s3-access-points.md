# Amazon S3 Access Points

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — regional S3 Access Point endpoints document hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) with classical fallback (Multi-Region Access Points are explicitly excluded).
- **GovCloud / FIPS:** Regional general-purpose S3 Access Points in GovCloud inherit S3 FIPS/non-FIPS PQ-TLS; S3 Express One Zone directory buckets are unavailable in GovCloud.

## Documentation

- **Primary AWS Documentation:** [Amazon S3 Access Points Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3.html)
- **PQC Documentation:**
  - [Using hybrid post-quantum TLS with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryptionInTransit.PQ-TLS.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
