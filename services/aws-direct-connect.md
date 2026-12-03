# AWS Direct Connect

- **Score:** 3 — Supports PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** No — Direct Connect API endpoints support hybrid ML-KEM PQ-TLS (e.g., for MACsec key association); MACsec circuit encryption uses symmetric `AES-256-GCM-XPN` with no asymmetric PQ circuit key exchange.

## Documentation

- **Primary AWS Documentation:** [AWS Direct Connect Documentation](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_directconnect](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_directconnect.html)
- **PQC Documentation:**
  - [MACsec security for AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
