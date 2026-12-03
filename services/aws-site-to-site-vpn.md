# AWS Site-to-Site VPN

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports RFC 9370 required additional key exchange rounds on IKEv2 Phase 1 and Phase 2 with `ML-KEM-1024` (IANA method `37`; also `35`/`36`), `AES256-GCM-16`, and `SHA2-384`/`SHA2-512`.
- **GovCloud / FIPS:** Documented in all AWS commercial Regions and AWS GovCloud (US) Regions; requires IKEv2 and an RFC 9370-capable customer gateway.

## Documentation

- **Primary AWS Documentation:** [AWS Site-to-Site VPN Documentation](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ec2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ec2.html)
- **PQC Documentation:**
  - [Configure Site-to-Site VPN tunnel options](https://docs.aws.amazon.com/vpn/latest/s2svpn/tunnel-configure.html)
  - [EC2 API: VpnAdditionalKeyExchangeRequest](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_VpnAdditionalKeyExchangeRequest.html)
  - [AWS Site-to-Site VPN post-quantum announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/site-to-site-vpn-post-quantum/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_ec2 as ec2, custom_resources as cr


class SiteToSiteVpnPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        customer_gateway_id: str,
        vpn_gateway_id: str,
        tunnel_outside_ip: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        vpn = ec2.CfnVPNConnection(
            self,
            "PqcSiteToSiteVpn",
            type="ipsec.1",
            customer_gateway_id=customer_gateway_id,
            vpn_gateway_id=vpn_gateway_id,
        )

        # Because CloudFormation's VpnTunnelOptionsSpecification does not yet publish
        # a typed item schema for Phase1/Phase2AdditionalKeyExchanges, invoke the
        # documented EC2 ModifyVpnTunnelOptions API (VpnAdditionalKeyExchangeRequest)
        # to require RFC 9370 ML-KEM-1024 (IANA method 37) on IKEv2 Phase 1 and Phase 2.
        # Repeat for the second tunnel's outside IP address.
        cr.AwsCustomResource(
            self,
            "EnforceTunnel1MlKem1024",
            on_update=cr.AwsSdkCall(
                service="EC2",
                action="modifyVpnTunnelOptions",
                parameters={
                    "VpnConnectionId": vpn.ref,
                    "VpnTunnelOutsideIpAddress": tunnel_outside_ip,
                    "TunnelOptions": {
                        "IKEVersions": [{"Value": "ikev2"}],
                        "Phase1EncryptionAlgorithms": [{"Value": "AES256-GCM-16"}],
                        "Phase2EncryptionAlgorithms": [{"Value": "AES256-GCM-16"}],
                        "Phase1IntegrityAlgorithms": [{"Value": "SHA2-384"}],
                        "Phase2IntegrityAlgorithms": [{"Value": "SHA2-384"}],
                        "Phase1DHGroupNumbers": [{"Value": 20}],
                        "Phase2DHGroupNumbers": [{"Value": 20}],
                        "Phase1AdditionalKeyExchanges": [
                            {
                                "AdditionalKeyExchangeRound": 1,
                                "KeyExchangeMethods": [{"Value": 37}],
                                "Requirement": "required",
                            }
                        ],
                        "Phase2AdditionalKeyExchanges": [
                            {
                                "AdditionalKeyExchangeRound": 1,
                                "KeyExchangeMethods": [{"Value": 37}],
                                "Requirement": "required",
                            }
                        ],
                    },
                },
                physical_resource_id=cr.PhysicalResourceId.of("VpnTunnel1MlKem1024"),
            ),
            policy=cr.AwsCustomResourcePolicy.from_sdk_calls(
                resources=cr.AwsCustomResourcePolicy.ANY_RESOURCE
            ),
        )
```
