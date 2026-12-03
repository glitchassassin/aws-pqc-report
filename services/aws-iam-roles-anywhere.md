# AWS IAM Roles Anywhere

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_DSA_87` CA trust anchors (AWS Private CA or external CA bundle) and ML-DSA end-entity certificates with IAM Roles Anywhere Credential Helper v1.7.3+.
- **GovCloud / FIPS:** Available in commercial Regions and AWS GovCloud (US); requires updated Credential Helper (`aws_signing_helper`) supporting ML-DSA.

## Documentation

- **Primary AWS Documentation:** [AWS IAM Roles Anywhere Documentation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rolesanywhere](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rolesanywhere.html)
- **PQC Documentation:**
  - [IAM Roles Anywhere Trust Anchors](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/getting-started.html)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import (
    Stack,
    aws_acmpca as acmpca,
    aws_iam as iam,
    aws_rolesanywhere as rolesanywhere,
)


class RolesAnywherePqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # ML-DSA-87 Private CA used as the exclusive root of trust
        pqc_ca = acmpca.CfnCertificateAuthority(
            self,
            "MlDsa87Ca",
            type="ROOT",
            key_algorithm="ML_DSA_87",
            signing_algorithm="ML_DSA_87",
            subject=acmpca.CfnCertificateAuthority.SubjectProperty(
                common_name="roles-anywhere-pqc.internal.example.com",
                organization="Example Org",
                country="US",
            ),
        )

        # Enforce ML-DSA authentication by pinning Trust Anchor to the ML-DSA CA
        trust_anchor = rolesanywhere.CfnTrustAnchor(
            self,
            "MlDsaTrustAnchor",
            name="pqc-ml-dsa-87-trust-anchor",
            enabled=True,
            source=rolesanywhere.CfnTrustAnchor.SourceProperty(
                source_type="AWS_ACM_PCA",
                source_data=rolesanywhere.CfnTrustAnchor.SourceDataProperty(
                    acm_pca_arn=pqc_ca.attr_arn,
                ),
            ),
        )

        workload_role = iam.Role(
            self,
            "PqcWorkloadRole",
            assumed_by=iam.ServicePrincipal("rolesanywhere.amazonaws.com"),
        )

        rolesanywhere.CfnProfile(
            self,
            "PqcRolesAnywhereProfile",
            name="pqc-workload-profile",
            enabled=True,
            role_arns=[workload_role.role_arn],
        ).add_dependency(trust_anchor)
```
