# AWS Transfer Family (SFTP)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Migration & Transfer
- **CNSA 2.0 Alignment:** ⭐ Yes — SFTP policies `TransferSecurityPolicy-FIPS-2025-03` and `TransferSecurityPolicy-2025-03` support hybrid `mlkem1024nistp384-sha384` (alongside ML-KEM-768 and classical fallback).
- **GovCloud / FIPS:** `TransferSecurityPolicy-FIPS-2025-03` uses FIPS-validated AWS-LC; AWS GovCloud (US) requires `endpoint_type="VPC"` with `endpoint_details` rather than `PUBLIC`.

## Documentation

- **Primary AWS Documentation:** [AWS Transfer Family (SFTP) Documentation](https://docs.aws.amazon.com/transfer/latest/userguide/what-is-aws-transfer-family.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_transfer](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_transfer.html)
- **PQC Documentation:**
  - [Post-quantum security policies in AWS Transfer Family](https://docs.aws.amazon.com/transfer/latest/userguide/post-quantum-security-policies.html)
  - [AWS Transfer Family in AWS GovCloud (US)](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-tf.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_transfer as transfer


class TransferFamilyPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enable hybrid ML-KEM SFTP key exchange (mlkem1024nistp384-sha384,
        # mlkem768nistp256-sha256, mlkem768x25519-sha256) with FIPS validation.
        # Commercial deployments can use endpoint_type="PUBLIC"; AWS GovCloud (US)
        # requires endpoint_type="VPC" with endpoint_details (vpc_id, subnet_ids,
        # security_group_ids).
        transfer.CfnServer(
            self,
            "PqcSftpServer",
            protocols=["SFTP"],
            endpoint_type="PUBLIC",
            security_policy_name="TransferSecurityPolicy-FIPS-2025-03",
        )
```
