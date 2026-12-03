# Amazon Elastic Container Registry (ECR)

- **Score:** 3 — Supports PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS; Docker registry data-plane endpoints and Signer/Notation image signatures are not established as PQ-enabled.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [Amazon Elastic Container Registry (ECR) Documentation](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ecr](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ecr.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
