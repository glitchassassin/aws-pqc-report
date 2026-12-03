# AWS Direct Connect

- **Score:** 5 — Does not support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** No — MACsec encrypts L2 traffic with `AES-256-GCM-XPN` (symmetric, quantum-resistant), while CAK provisioning/BGP has no PQC asymmetric key exchange; AWS recommends PQ-TLS SDKs when calling `AssociateMacSecKey`.

## Documentation

- **Primary AWS Documentation:** [AWS Direct Connect Documentation](https://docs.aws.amazon.com/directconnect/latest/UserGuide/Welcome.html)
- **AWS CDK v2 (Python) Documentation:** [AWS CDK v2 Python API Reference (no dedicated construct module)](https://docs.aws.amazon.com/cdk/api/v2/python/modules.html)
- **PQC Documentation:** [MACsec security for AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)
