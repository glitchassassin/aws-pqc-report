# AWS Network Firewall

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — API endpoints support hybrid ML-KEM PQ-TLS and Network Firewall can pass PQ-TLS traffic (rule tuning may be needed); ML-KEM termination and ML-DSA certificates in TLS inspection are not documented.
- **GovCloud / FIPS:** API endpoint hybrid PQ-TLS documented on FIPS and non-FIPS endpoints in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Network Firewall Documentation](https://docs.aws.amazon.com/network-firewall/latest/developerguide/what-is-aws-network-firewall.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_networkfirewall](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_networkfirewall.html)
- **PQC Documentation:**
  - [TLS inspection considerations in AWS Network Firewall](https://docs.aws.amazon.com/network-firewall/latest/developerguide/tls-inspection-considerations.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
