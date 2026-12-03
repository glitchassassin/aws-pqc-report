# Amazon Elastic File System (EFS)

- **Score:** 3 — Supports PQC
- **Category:** Storage
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS; NFS data-plane mounts (`efs-proxy` in `efs-utils` 2.0.0+) are not documented as ML-KEM-enabled (`AES-256` at rest).
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [Amazon Elastic File System (EFS) Documentation](https://docs.aws.amazon.com/efs/latest/ug/whatisefs.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_efs](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_efs.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
