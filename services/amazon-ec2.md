# Amazon EC2

- **Score:** 4 — Can be configured to support PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** ⭐ Yes — Customer-managed Amazon Linux 2023 (AL2023.12+) supports `update-crypto-policies --set FIPS:PQ` / `DEFAULT:PQ` enabling OpenSSL 3.5+, GnuTLS 3.8.10+, and NSS 3.112+ with `ML-DSA-87` and `ML-KEM` hybrid key exchange (kernel FIPS mode is configured separately).
- **GovCloud / FIPS:** AL2023.12+ AMIs are available in commercial and AWS GovCloud (US) Regions; EC2 control-plane API PQ-TLS is not listed in AWS's readiness table.

## Documentation

- **Primary AWS Documentation:** [Amazon EC2 Documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ec2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ec2.html)
- **PQC Documentation:**
  - [Post-quantum cryptography on Amazon Linux 2023](https://docs.aws.amazon.com/linux/al2023/ug/crypto-policies-pq.html)
  - [FIPS mode on Amazon Linux 2023](https://docs.aws.amazon.com/linux/al2023/ug/fips-mode.html)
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
            # Enable PQ subpolicy (ML-KEM / ML-DSA-44/65/87 in OpenSSL 3.5+, GnuTLS, NSS).
            # Note: FIPS:PQ sets crypto-policies; kernel FIPS mode is configured separately.
            "update-crypto-policies --set FIPS:PQ",
            # Reboot so already-running services (such as sshd) adopt the updated policy.
            "reboot",
        )

        ec2.Instance(
            self,
            "Al2023PqcInstance",
            vpc=vpc,
            instance_type=ec2.InstanceType.of(
                ec2.InstanceClass.M7G, ec2.InstanceSize.MEDIUM
            ),
            machine_image=ec2.MachineImage.latest_amazon_linux2023(
                cpu_type=ec2.AmazonLinuxCpuType.ARM_64
            ),
            user_data=user_data,
        )
```
