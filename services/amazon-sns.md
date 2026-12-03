# Amazon Simple Notification Service (SNS)

- **Score:** 3 — Supports PQC
- **Category:** Application Integration
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS; SNS message signing (RSA/SHA256) and non-control-plane delivery paths are not documented as PQ-enabled.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [Amazon Simple Notification Service (SNS) Documentation](https://docs.aws.amazon.com/sns/latest/dg/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_sns](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_sns.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
