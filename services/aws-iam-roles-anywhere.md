# AWS IAM Roles Anywhere

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_DSA_87` CA trust anchors (AWS Private CA or external CA bundle) and ML-DSA end-entity certificates; requires Credential Helper v1.8.0+ and a role trust policy scoped to the ML-DSA trust anchor.
- **GovCloud / FIPS:** ML-DSA certificate authentication and hybrid PQ-TLS on API endpoints (FIPS & non-FIPS) are documented in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS IAM Roles Anywhere Documentation](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rolesanywhere](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rolesanywhere.html)
- **PQC Documentation:**
  - [IAM Roles Anywhere ML-DSA launch announcement](https://aws.amazon.com/about-aws/whats-new/2026/03/iam-roles-anywhere-post-quantum-digital-certificates/)
  - [IAM Roles Anywhere trust model](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trust-model.html)
  - [IAM Roles Anywhere Credential Helper](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/credential-helper.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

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

        # Create and activate an ML-DSA-87 Private CA as the exclusive root of trust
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

        root_cert = acmpca.CfnCertificate(
            self,
            "MlDsa87CaCert",
            certificate_authority_arn=pqc_ca.attr_arn,
            certificate_signing_request=pqc_ca.attr_certificate_signing_request,
            signing_algorithm="ML_DSA_87",
            template_arn="arn:aws:acm-pca:::template/RootCACertificate/V1",
            validity=acmpca.CfnCertificate.ValidityProperty(type="YEARS", value=10),
        )

        activation = acmpca.CfnCertificateAuthorityActivation(
            self,
            "MlDsa87CaActivation",
            certificate_authority_arn=pqc_ca.attr_arn,
            certificate=root_cert.attr_certificate,
            status="ACTIVE",
        )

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
        trust_anchor.add_dependency(activation)

        # Grant all required Roles Anywhere STS actions scoped to this ML-DSA trust anchor.
        # Workloads must use IAM Roles Anywhere Credential Helper v1.8.0+ with ML-DSA certs.
        workload_role = iam.Role(
            self,
            "PqcWorkloadRole",
            assumed_by=iam.PrincipalWithConditions(
                iam.ServicePrincipal("rolesanywhere.amazonaws.com"),
                conditions={
                    "ArnEquals": {"aws:SourceArn": trust_anchor.attr_trust_anchor_arn},
                },
            ),
        )
        workload_role.assume_role_policy.add_statements(
            iam.PolicyStatement(
                principals=[iam.ServicePrincipal("rolesanywhere.amazonaws.com")],
                actions=["sts:TagSession", "sts:SetSourceIdentity"],
                conditions={
                    "ArnEquals": {"aws:SourceArn": trust_anchor.attr_trust_anchor_arn},
                },
            )
        )

        rolesanywhere.CfnProfile(
            self,
            "PqcRolesAnywhereProfile",
            name="pqc-workload-profile",
            enabled=True,
            role_arns=[workload_role.role_arn],
        ).add_dependency(trust_anchor)
```
