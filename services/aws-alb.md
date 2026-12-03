# Elastic Load Balancing — Application Load Balancer (ALB)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Listener policy `ELBSecurityPolicy-TLS13-1-3-CNSA2-INTEROP1-FIPS-PQ-2026-07` offers pure `ML-KEM-1024` (`AES-256`, `SHA-384`, FIPS) with classical RFC 9151 fallback; `ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09` supports hybrid `SecP384r1MLKEM1024` ordered behind `X25519MLKEM768` and `SecP256r1MLKEM768` (clients must offer only `SecP384r1MLKEM1024` to negotiate 1024 on that policy).
- **GovCloud / FIPS:** CNSA 2.0 interop and FIPS PQ policies are documented in commercial and AWS GovCloud (US) Regions; console defaults to a PQ policy while CDK/CloudFormation default to classical `ELBSecurityPolicy-2016-08`.

## Documentation

- **Primary AWS Documentation:** [Elastic Load Balancing — Application Load Balancer (ALB) Documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_elasticloadbalancingv2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_elasticloadbalancingv2.html)
- **PQC Documentation:**
  - [Predefined security policies for Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html)
  - [ALB CNSA 2.0 TLS policies announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/alb-cnsa-2-0-tls-policies/)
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


class AlbPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        vpc: ec2.IVpc,
        certificate: acm.ICertificate,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        alb = elbv2.ApplicationLoadBalancer(
            self,
            "PqcAlb",
            vpc=vpc,
            internet_facing=True,
        )

        listener = alb.add_listener(
            "HttpsListener",
            port=443,
            certificates=[certificate],
            default_action=elbv2.ListenerAction.fixed_response(200),
        )

        # Configure CNSA 2.0 FIPS PQ policy (TLS 1.3, ML-KEM-1024 with secp384r1 fallback).
        # For broader TLS 1.2/1.3 hybrid ML-KEM compatibility, use:
        #   "ELBSecurityPolicy-TLS13-1-2-Res-FIPS-PQ-2025-09" or
        #   "ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09"
        cfn_listener = listener.node.default_child
        assert isinstance(cfn_listener, elbv2.CfnListener)
        cfn_listener.ssl_policy = "ELBSecurityPolicy-TLS13-1-3-CNSA2-INTEROP1-FIPS-PQ-2026-07"
```
