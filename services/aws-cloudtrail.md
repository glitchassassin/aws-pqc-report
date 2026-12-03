# AWS CloudTrail

- **Score:** 5 — Does not support PQC
- **Category:** Management & Governance
- **CNSA 2.0 Alignment:** No — log file integrity digest signing uses classical RSA with SHA-256; CloudTrail's own API PQ-TLS is unconfirmed (CloudTrail `tlsDetails.keyExchange` logs negotiated PQ-TLS for supported services).

## Documentation

- **Primary AWS Documentation:** [AWS CloudTrail Documentation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudtrail](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudtrail.html)
- **PQC Documentation:**
  - [CloudTrail log file integrity validation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html)
  - [CloudTrail record contents (`tlsDetails`)](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
