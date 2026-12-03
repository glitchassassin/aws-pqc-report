# Amazon EC2

- **Score:** 4 — Can be configured to support PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** ⭐ Yes — Amazon Linux 2023 (AL2023.12+) supports `update-crypto-policies --set FIPS:PQ` / `DEFAULT:PQ` enabling OpenSSL 3.5+ `SecP384r1MLKEM1024` and `ML-DSA-87`.
- **GovCloud / FIPS:** `FIPS:PQ` subpolicy is supported on AL2023.12+ AMIs in commercial and AWS GovCloud (US) Regions; EC2 instance metadata/control-plane API endpoints follow AWS's regional PQ-TLS rollout.

## Documentation

- **Primary AWS Documentation:** [Amazon EC2 Documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ec2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ec2.html)
- **PQC Documentation:**
  - [Post-quantum cryptography on Amazon Linux 2023](https://docs.aws.amazon.com/linux/al2023/ug/crypto-policies.html)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_ec2 as ec2


class Ec2Al2023PqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        user_data = ec2.UserData.for_linux()
        user_data.add_commands(
            "dnf -y install crypto-policies-scripts",
            "dnf -y update crypto-policies crypto-policies-scripts",
            # Enable FIPS + Post-Quantum subpolicy (ML-KEM / ML-DSA in OpenSSL 3.5+, GnuTLS, NSS)
            # For non-FIPS workloads, use: update-crypto-policies --set DEFAULT:PQ
            "update-crypto-policies --set FIPS:PQ",
        )

        ec2.Instance(
            self,
            "Al2023PqcInstance",
            vpc=vpc,
            instance_type=ec2.InstanceType.of(
                ec2.InstanceClass.M7G, ec2.InstanceSize.MEDIUM
            ),
            machine_image=ec2.MachineImage.latest_amazon_linux2023(),
            user_data=user_data,
        )
```
