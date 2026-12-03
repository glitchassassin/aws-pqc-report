# AWS KMS Custom Key Store (CloudHSM)

- **Score:** 5 — Does not support PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — CloudHSM custom key stores support symmetric KMS keys only (KMS API front-door PQ-TLS still protects API transport; use AWS CloudHSM directly for ML-DSA-87).

## Documentation

- **Primary AWS Documentation:** [AWS KMS Custom Key Store (CloudHSM) Documentation](https://docs.aws.amazon.com/kms/latest/developerguide/custom-key-store-overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_kms](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_kms.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
