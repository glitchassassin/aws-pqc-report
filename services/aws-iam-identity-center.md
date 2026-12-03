# AWS IAM Identity Center

- **Score:** 3 — Supports PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** No — service/control-plane endpoints support hybrid PQ-TLS (`ML-KEM-768`); SAML/OIDC federation signatures remain classical RSA/ECDSA.
- **GovCloud / FIPS:** Verify AWS GovCloud (US) endpoint PQ-TLS parity.

## Documentation

- **Primary AWS Documentation:** [AWS IAM Identity Center Documentation](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_sso](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_sso.html)
- **PQC Documentation:**
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
