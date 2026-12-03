# AWS CloudHSM

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML-DSA-87` (plus `ML-DSA-44` and `ML-DSA-65`) in FIPS 140-3 Level 3 mode on `hsm2m.medium` clusters.
- **GovCloud / FIPS:** Requires `hsm2m.medium` (FIPS 140-3 Level 3); legacy `hsm1.medium` clusters do not support ML-DSA. Verify `hsm2m.medium` availability in AWS GovCloud (US).

## Documentation

- **Primary AWS Documentation:** [AWS CloudHSM Documentation](https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudhsm](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudhsm.html)
- **PQC Documentation:**
  - [AWS CloudHSM CLI: key generate-asymmetric-pair ml-dsa](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-key-generate-asymmetric-pair.html)
  - [AWS CloudHSM CLI: crypto sign ml-dsa](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-crypto-sign.html)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_cloudhsm as cloudhsm


class CloudHsmPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        private_subnet_ids: list[str],
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Provision FIPS 140-3 Level 3 hsm2m.medium cluster (required for ML-DSA-44/65/87)
        # After cluster activation, create ML-DSA-87 keys via CloudHSM CLI:
        #   key generate-asymmetric-pair ml-dsa --mldsa-algorithm ML-DSA-87 --label pqc-signing-key
        cloudhsm.CfnCluster(
            self,
            "PqcCloudHsmCluster",
            hsm_type="hsm2m.medium",
            mode="FIPS",
            subnet_ids=private_subnet_ids,
        )
```
