# Elastic Load Balancing — Network Load Balancer (NLB)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Named PQ policies (`ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09`, `ELBSecurityPolicy-TLS13-1-3-PQ-2025-09`) support hybrid `SecP384r1MLKEM1024` alongside ML-KEM-768 groups and classical fallback; clients should offer only `SecP384r1MLKEM1024` to ensure 1024-bit negotiation.
- **GovCloud / FIPS:** PQ policies are documented in commercial, AWS GovCloud (US), and China Regions; CDK/CloudFormation default to classical `ELBSecurityPolicy-2016-08` unless overridden.

## Documentation

- **Primary AWS Documentation:** [Elastic Load Balancing — Network Load Balancer (NLB) Documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_elasticloadbalancingv2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_elasticloadbalancingv2.html)
- **PQC Documentation:**
  - [Predefined security policies for Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html)
  - [NLB post-quantum TLS announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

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
            target_type=elbv2.TargetType.IP,
        )

        # Configure FIPS hybrid PQ policy (ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09)
        # supporting SecP384r1MLKEM1024 / X25519MLKEM768. For TLS 1.3-only (non-FIPS),
        # use elbv2.SslPolicy.TLS13_13_PQ.
        nlb.add_listener(
            "TlsListener",
            port=443,
            protocol=elbv2.Protocol.TLS,
            ssl_policy=elbv2.SslPolicy.FIPS_TLS13_12_RES_PQ,
            certificates=[elbv2.ListenerCertificate.from_arn(certificate.certificate_arn)],
            default_target_groups=[target_group],
        )
```
