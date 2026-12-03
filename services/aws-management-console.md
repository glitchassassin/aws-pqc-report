# AWS Management Console

- **Score:** 3 — Supports PQC
- **Category:** Management & Governance
- **CNSA 2.0 Alignment:** No — browser-to-console frontends negotiate hybrid PQ-TLS (`X25519MLKEM768`) with modern browsers (Chrome 131+, Firefox 132+) via CloudFront/AWS edge.
- **GovCloud / FIPS:** Verify AWS GovCloud (US) console edge PQ-TLS negotiation via browser TLS inspection.

## Documentation

- **Primary AWS Documentation:** [AWS Management Console Documentation](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/getting-started.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
