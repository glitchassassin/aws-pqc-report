# AWS Private Certificate Authority (Private CA)

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_DSA_87` (as well as `ML_DSA_44` and `ML_DSA_65`) for root/subordinate CAs and issued X.509 certificates.
- **GovCloud / FIPS:** ML-DSA CAs are backed by FIPS-validated HSMs; verify AWS GovCloud (US) Regional availability for `ML_DSA_*` key algorithms before deployment.

## Documentation

- **Primary AWS Documentation:** [AWS Private Certificate Authority (Private CA) Documentation](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_acmpca](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_acmpca.html)
- **PQC Documentation:**
  - [Post-quantum cryptography in AWS Private CA](https://docs.aws.amazon.com/privateca/latest/userguide/PcaCreateCa.html)
  - [Post-quantum (ML-DSA) code signing with AWS Private CA & AWS KMS](https://aws.amazon.com/blogs/security/post-quantum-ml-dsa-code-signing-with-aws-private-ca-and-aws-kms/)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_acmpca as acmpca, aws_iam as iam


class PrivateCaPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enforce CNSA 2.0 ML-DSA-87 on Private CA root/subordinate authority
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

        # Enforce ML-DSA-only certificate issuance via IAM policy condition
        iam.ManagedPolicy(
            self,
            "EnforceMlDsaIssuancePolicy",
            statements=[
                iam.PolicyStatement(
                    actions=["acm-pca:IssueCertificate"],
                    resources=[ca.attr_arn],
                    conditions={
                        "StringLike": {"acm-pca:x509Key/algorithm": "ML_DSA_*"}
                    },
                )
            ],
        )
```
