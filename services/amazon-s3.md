# Amazon Simple Storage Service (S3)

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — regional, PrivateLink interface, and GovCloud S3 endpoints document hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) with classical fallback (`AES-256` at rest); Multi-Region Access Points are excluded.
- **GovCloud / FIPS:** Hybrid PQ-TLS is documented on both FIPS and non-FIPS endpoints in commercial and AWS GovCloud (US) Regions; CloudTrail `tlsDetails.keyExchange` logs negotiated PQ groups.

## Documentation

- **Primary AWS Documentation:** [Amazon Simple Storage Service (S3) Documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_s3](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_s3.html)
- **PQC Documentation:**
  - [Using hybrid post-quantum TLS with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingEncryptionInTransit.PQ-TLS.html)
  - [Amazon S3 PQ-TLS CloudTrail announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-s3-post-quantum-tls-aws-cloudtrail/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
