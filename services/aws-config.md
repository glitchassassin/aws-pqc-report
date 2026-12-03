# AWS Config

- **Score:** 3 — Supports PQC
- **Category:** Management & Governance
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS (with CloudTrail `tlsDetails.keyExchange` visibility); AWS also publishes sample custom Config rules to audit ALB/NLB/API Gateway PQ policies.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [AWS Config Documentation](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_config](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_config.html)
- **PQC Documentation:**
  - [Automating post-quantum cryptography readiness using AWS Config](https://aws.amazon.com/blogs/security/automating-post-quantum-cryptography-readiness-using-aws-config/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
