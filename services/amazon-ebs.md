# Amazon Elastic Block Store (EBS)

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS (`AES-256` symmetric encryption at rest); EBS Direct APIs data-plane PQ-TLS is unconfirmed.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [Amazon Elastic Block Store (EBS) Documentation](https://docs.aws.amazon.com/ebs/latest/userguide/what-is-ebs.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ec2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ec2.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
