# Amazon RDS for MariaDB

- **Score:** 3 — Supports PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** No — RDS for MariaDB 12.3.3+, 11.8.9+, and 11.4.13+ automatically negotiate hybrid ML-KEM-768 over TLS 1.3 with classical fallback (verify via `Ssl_named_group`); `ML-KEM-1024` and PQ-only enforcement are not documented.

## Documentation

- **Primary AWS Documentation:** [Amazon RDS for MariaDB Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MariaDB.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rds](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rds.html)
- **PQC Documentation:**
  - [MariaDB versions on Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MariaDB.Concepts.VersionMgmt.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
