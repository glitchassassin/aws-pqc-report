# Amazon DocumentDB (with MongoDB compatibility)

- **Score:** 3 — Supports PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** ⭐ Yes — Instance-based DocumentDB 8.0.3+ clusters support hybrid `SecP384r1MLKEM1024` over TLS 1.3 (ordered third behind `X25519MLKEM768` and `SecP256r1MLKEM768`, with classical fallback; clients must offer only `SecP384r1MLKEM1024` to negotiate 1024; observable via `TLSHandshakesPostQuantum`); control-plane endpoints also support hybrid PQ-TLS.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS is documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable; data-plane requires upgrading instance-based clusters to v8.0.3+.

## Documentation

- **Primary AWS Documentation:** [Amazon DocumentDB (with MongoDB compatibility) Documentation](https://docs.aws.amazon.com/documentdb/latest/developerguide/what-is.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_docdb](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_docdb.html)
- **PQC Documentation:**
  - [Encrypting data in transit in Amazon DocumentDB](https://docs.aws.amazon.com/documentdb/latest/devguide/security.encryption.ssl.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
