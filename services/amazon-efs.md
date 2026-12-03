# Amazon Elastic File System (EFS)

- **Score:** 5 — Does not support PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — EFS mount helper (`amazon-efs-utils` / stunnel) encryption in transit does not yet expose PQ-TLS configuration (at-rest uses AES-256).

## Documentation

- **Primary AWS Documentation:** [Amazon Elastic File System (EFS) Documentation](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_efs](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_efs.html)
- **PQC Documentation:** None (service-specific PQC documentation not published)
