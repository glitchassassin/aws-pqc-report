# Elastic Load Balancing — Network Load Balancer (NLB)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09` and `ELBSecurityPolicy-TLS13-1-3-PQ-2025-09`, including `SecP384r1MLKEM1024` (with classical fallback).
- **GovCloud / FIPS:** FIPS PQ policy (`ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09`) is supported; CDK/CloudFormation requires explicit policy selection.

## Documentation

- **Primary AWS Documentation:** [Elastic Load Balancing — Network Load Balancer (NLB) Documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_elasticloadbalancingv2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_elasticloadbalancingv2.html)
- **PQC Documentation:**
  - [TLS listeners for your Network Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/create-tls-listener.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import (
    Stack,
    aws_certificatemanager as acm,
    aws_ec2 as ec2,
    aws_elasticloadbalancingv2 as elbv2,
)


class NlbPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        vpc: ec2.IVpc,
        certificate: acm.ICertificate,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        nlb = elbv2.NetworkLoadBalancer(
            self,
            "PqcNlb",
            vpc=vpc,
            internet_facing=True,
        )

        target_group = elbv2.NetworkTargetGroup(
            self,
            "TlsTargets",
            vpc=vpc,
            port=443,
            protocol=elbv2.Protocol.TLS,
        )

        listener = nlb.add_listener(
            "TlsListener",
            port=443,
            protocol=elbv2.Protocol.TLS,
            certificates=[elbv2.ListenerCertificate.from_arn(certificate.certificate_arn)],
            default_target_groups=[target_group],
        )

        # Configure FIPS hybrid PQ policy supporting SecP384r1MLKEM1024 / X25519MLKEM768.
        # For TLS 1.3 only (non-FIPS), use "ELBSecurityPolicy-TLS13-1-3-PQ-2025-09".
        cfn_listener = listener.node.default_child
        assert isinstance(cfn_listener, elbv2.CfnListener)
        cfn_listener.ssl_policy = "ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09"
```
