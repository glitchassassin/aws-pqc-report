# AWS CloudHSM

- **Score:** 4 — Can be configured to support PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML-DSA-87` (plus `ML-DSA-44` and `ML-DSA-65`) on `hsm2m.medium` clusters in FIPS mode (since September 1, 2026); FIPS mode allows classical keys to coexist with no documented key-type enforcement control.
- **GovCloud / FIPS:** `hsm2m.medium` FIPS clusters and control-plane hybrid PQ-TLS (FIPS & non-FIPS) are documented in commercial and AWS GovCloud (US) Regions; `CfnCluster` provisions the cluster shell only (HSM creation, initialization, and activation are separate steps).

## Documentation

- **Primary AWS Documentation:** [AWS CloudHSM Documentation](https://docs.aws.amazon.com/cloudhsm/latest/userguide/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudhsm](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudhsm.html)
- **PQC Documentation:**
  - [AWS CloudHSM CLI: key generate-asymmetric-pair ml-dsa](https://docs.aws.amazon.com/cloudhsm/latest/userguide/cloudhsm_cli-key-generate-asymmetric-pair-mldsa.html)
  - [AWS CloudHSM FIPS validation](https://docs.aws.amazon.com/cloudhsm/latest/userguide/fips-validation.html)
  - [AWS CloudHSM in AWS GovCloud (US)](https://docs.aws.amazon.com/govcloud-us/latest/UserGuide/govcloud-cloudhsm.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Support PQC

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

        # Provision an hsm2m.medium cluster shell in FIPS mode (ML-DSA-44/65/87 supported
        # in FIPS mode starting September 1, 2026; classical keys can coexist).
        # Creating HSM instances, initializing, and activating the cluster are separate
        # post-deployment steps, after which you can generate an ML-DSA-87 key pair via CLI:
        #   key generate-asymmetric-pair ml-dsa \
        #     --mldsa-algorithm ML-DSA-87 \
        #     --public-label pqc-signing-pub \
        #     --private-label pqc-signing-priv \
        #     --public-attributes verify=true \
        #     --private-attributes sign=true
        cloudhsm.CfnCluster(
            self,
            "PqcCloudHsmCluster",
            hsm_type="hsm2m.medium",
            mode="FIPS",
            subnet_ids=private_subnet_ids,
        )
```
