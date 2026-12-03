# AWS CloudTrail

- **Score:** 6 — PQC is not relevant
- **Category:** Management & Governance
- **CNSA 2.0 Alignment:** Not applicable — audit logging service; records negotiated PQ-TLS algorithms in `tlsDetails.keyExchange` (e.g., `X25519MLKEM768`) for S3, KMS, Secrets Manager, and Payment Cryptography.

## Documentation

- **Primary AWS Documentation:** [AWS CloudTrail Documentation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudtrail](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudtrail.html)
- **PQC Documentation:**
  - [CloudTrail record contents (`tlsDetails`)](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
