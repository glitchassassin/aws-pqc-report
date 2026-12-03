# Amazon Cognito

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — user pool custom domains support post-quantum-ready TLS policies (`TLS_V1_3_2025`, `TLS_V1_2_2021`) with classical TLS 1.3 fallback; JWT signing uses RS256 and Cognito API transport PQ-TLS is unconfirmed.

## Documentation

- **Primary AWS Documentation:** [Amazon Cognito Documentation](https://docs.aws.amazon.com/cognito/latest/developerguide/what-is-amazon-cognito.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cognito](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cognito.html)
- **PQC Documentation:**
  - [Cognito API: CustomDomainConfigType](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CustomDomainConfigType.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
