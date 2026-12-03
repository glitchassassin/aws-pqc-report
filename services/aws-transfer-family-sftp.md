# AWS Transfer Family (SFTP)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Migration & Transfer
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `TransferSecurityPolicy-FIPS-2025-03` and `TransferSecurityPolicy-2025-03` for SFTP, including `mlkem1024nistp384-sha384` (with classical fallback).
- **GovCloud / FIPS:** `TransferSecurityPolicy-FIPS-2025-03` uses FIPS-validated AWS-LC; legacy experimental Kyber policies (`*-Experimental-2023-04`) are deprecated.

## Documentation

- **Primary AWS Documentation:** [AWS Transfer Family (SFTP) Documentation](https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_transfer](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_transfer.html)
- **PQC Documentation:**
  - [Security policies for AWS Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/security-policies.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_transfer as transfer


class TransferFamilyPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enable hybrid ML-KEM SFTP key exchange (mlkem1024nistp384-sha384,
        # mlkem768nistp256-sha256, mlkem768x25519-sha256) with FIPS validation.
        # For non-FIPS workloads, use "TransferSecurityPolicy-2025-03".
        transfer.CfnServer(
            self,
            "PqcSftpServer",
            protocols=["SFTP"],
            endpoint_type="PUBLIC",
            security_policy_name="TransferSecurityPolicy-FIPS-2025-03",
        )
```
