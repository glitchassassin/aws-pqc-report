# Amazon RDS for MySQL

- **Score:** 3 — Supports PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** No — RDS for MySQL 8.4.11+ and 9.7 automatically negotiate hybrid ML-KEM-768 (`X25519MLKEM768`, `SecP256r1MLKEM768`) over TLS 1.3 with classical fallback; `ML-KEM-1024` and PQ-only enforcement are not documented.

## Documentation

- **Primary AWS Documentation:** [Amazon RDS for MySQL Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_MySQL.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rds](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rds.html)
- **PQC Documentation:**
  - [Using SSL/TLS to encrypt a connection to a MySQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/MySQL.Concepts.SSLSupport.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
