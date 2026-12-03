# AWS Private Certificate Authority (Private CA)

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_DSA_87` (plus `ML_DSA_44` and `ML_DSA_65`) for root/subordinate CAs and issued X.509 certificates; enforce CSR subject keys across principals via SCP/RCP on `acm-pca:x509Key/algorithm` (`ML-DSA-87`).
- **GovCloud / FIPS:** ML-DSA Private CA and hybrid PQ-TLS on Private CA API endpoints (FIPS & non-FIPS) are documented in commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Private Certificate Authority (Private CA) Documentation](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_acmpca](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_acmpca.html)
- **PQC Documentation:**
  - [Private CA Certificate Guard condition keys](https://docs.aws.amazon.com/privateca/latest/userguide/certguard-condition-keys.html)
  - [Private CA Certificate Guard supported policy types](https://docs.aws.amazon.com/privateca/latest/userguide/certguard-policy-types.html)
  - [Private CA Certificate Guard example policies](https://docs.aws.amazon.com/privateca/latest/userguide/certguard-example-policies.html)
  - [AWS Private CA ML-DSA launch announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/aws-private-ca-post-quantum-digital-certificates/)
  - [Post-quantum (ML-DSA) code signing with AWS Private CA & AWS KMS](https://aws.amazon.com/blogs/security/post-quantum-ml-dsa-code-signing-with-aws-private-ca-and-aws-kms/)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import (
    Stack,
    aws_acmpca as acmpca,
    aws_iam as iam,
    aws_organizations as organizations,
)


class PrivateCaPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        org_target_id: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Create and activate a CNSA 2.0 ML-DSA-87 Root Private CA
        ca = acmpca.CfnCertificateAuthority(
            self,
            "MlDsa87RootCa",
            type="ROOT",
            key_algorithm="ML_DSA_87",
            signing_algorithm="ML_DSA_87",
            subject=acmpca.CfnCertificateAuthority.SubjectProperty(
                common_name="pqc-root.internal.example.com",
                organization="Example Org",
                country="US",
            ),
        )

        root_cert = acmpca.CfnCertificate(
            self,
            "MlDsa87RootCert",
            certificate_authority_arn=ca.attr_arn,
            certificate_signing_request=ca.attr_certificate_signing_request,
            signing_algorithm="ML_DSA_87",
            template_arn="arn:aws:acm-pca:::template/RootCACertificate/V1",
            validity=acmpca.CfnCertificate.ValidityProperty(type="YEARS", value=10),
        )

        acmpca.CfnCertificateAuthorityActivation(
            self,
            "MlDsa87RootCaActivation",
            certificate_authority_arn=ca.attr_arn,
            certificate=root_cert.attr_certificate,
            status="ACTIVE",
        )

        # Enforce ML-DSA-87 CSR subject public keys across all principals in the
        # target OU/account via an Organizations SCP (RCPs are also supported;
        # RAM resource policies are Allow-only). Note the hyphenated condition value.
        organizations.CfnPolicy(
            self,
            "DenyNonMlDsa87SubjectKeysScp",
            name="DenyNonMlDsa87PrivateCaCerts",
            description="Require ML-DSA-87 subject keys on certificates issued by this CA",
            type="SERVICE_CONTROL_POLICY",
            target_ids=[org_target_id],
            content=iam.PolicyDocument(
                statements=[
                    iam.PolicyStatement(
                        sid="DenyNonMlDsa87SubjectKeys",
                        effect=iam.Effect.DENY,
                        actions=["acm-pca:IssueCertificate"],
                        resources=[ca.attr_arn],
                        conditions={
                            "StringNotEquals": {
                                "acm-pca:x509Key/algorithm": "ML-DSA-87"
                            }
                        },
                    )
                ]
            ).to_json(),
        )
```
