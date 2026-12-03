# AWS IoT Core

- **Score:** 5 — Does not support PQC
- **Category:** Internet of Things (IoT)
- **CNSA 2.0 Alignment:** No — `IoTSecurityPolicy_TLS13_1_3_2022_10` supports TLS 1.3 with classical curves only; ML-KEM and ML-DSA device certificates are not yet supported.
- **GovCloud / FIPS:** GovCloud uses `IoTSecurityPolicy_TLS13_1_2_2022_01` (FIPS classical TLS 1.2/1.3, no PQ).

## Documentation

- **Primary AWS Documentation:** [AWS IoT Core Documentation](https://docs.aws.amazon.com/iot/latest/developerguide/what-is-aws-iot.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_iot](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_iot.html)
- **PQC Documentation:**
  - [TLS security policies in AWS IoT Core](https://docs.aws.amazon.com/iot/latest/developerguide/transport-security.html)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)
