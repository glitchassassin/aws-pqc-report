# Amazon Aurora MySQL

- **Score:** 3 — Supports PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** No — Aurora MySQL 8.4.8+ automatically negotiates hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) over TLS 1.3 with classical fallback (verify via `Aurora_ssl_named_group`); `ML-KEM-1024` is not documented.

## Documentation

- **Primary AWS Documentation:** [Amazon Aurora MySQL Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.AuroraMySQL.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rds](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rds.html)
- **PQC Documentation:**
  - [Aurora MySQL 8.4.8 release notes](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraMySQLReleaseNotes/AuroraMySQL.Updates.848.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
