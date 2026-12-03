# AWS Site-to-Site VPN

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports RFC 9370 additional key exchange with `ML-KEM-1024` (IANA method `37`; also `35`/`36`), `AES256-GCM-16`, and `SHA2-384`/`SHA2-512` over IKEv2.
- **GovCloud / FIPS:** Requires IKEv2 and an RFC 9370-capable customer gateway; confirm Regional availability in AWS GovCloud (US).

## Documentation

- **Primary AWS Documentation:** [AWS Site-to-Site VPN Documentation](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ec2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ec2.html)
- **PQC Documentation:**
  - [Tunnel options for your Site-to-Site VPN connection](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPNTunnels.html)
  - [AWS::EC2::VPNConnection VpnTunnelOptionsSpecification](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-ec2-vpnconnection-vpntunneloptionsspecification.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_ec2 as ec2


class SiteToSiteVpnPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        customer_gateway_id: str,
        vpn_gateway_id: str,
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

        # Enforce IKEv2 + RFC 9370 ML-KEM-1024 (IANA method 37) as required on both tunnels
        tunnel_spec = {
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
                    "KeyExchangeMethods": [37],  # 37=ML-KEM-1024 (36=ML-KEM-768, 35=ML-KEM-512)
                    "Requirement": "required",
                }
            ],
            "Phase2AdditionalKeyExchanges": [
                {
                    "AdditionalKeyExchangeRound": 1,
                    "KeyExchangeMethods": [37],
                    "Requirement": "required",
                }
            ],
        }
        vpn.add_property_override("VpnTunnelOptionsSpecifications", [tunnel_spec, tunnel_spec])
```
