# Amazon FSx for OpenZFS

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — shared Amazon FSx control-plane API endpoints support hybrid ML-KEM PQ-TLS; NFS data-plane transport is not documented as ML-KEM-enabled.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in all available Regions (variant-specific FIPS applicability unstated).

## Documentation

- **Primary AWS Documentation:** [Amazon FSx for OpenZFS Documentation](https://docs.aws.amazon.com/fsx/latest/OpenZFSGuide/what-is-openzfs.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_fsx](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_fsx.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
