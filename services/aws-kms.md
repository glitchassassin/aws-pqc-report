# AWS Key Management Service (KMS)

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_KEM_1024` (`ENCAPSULATE_DECAPSULATE`), `ML_DSA_87` (`SIGN_VERIFY`), `AES-256`, and `SecP384r1MLKEM1024` hybrid PQ-TLS on API endpoints.
- **GovCloud / FIPS:** ML-KEM and ML-DSA keys are backed by FIPS 140-3 Level 3 HSMs; hybrid PQ-TLS is supported on both standard and FIPS 140-3 endpoints across commercial and AWS GovCloud (US) Regions.

## Documentation

- **Primary AWS Documentation:** [AWS Key Management Service (KMS) Documentation](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_kms](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_kms.html)
- **PQC Documentation:**
  - [Post-quantum cryptography in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqtls.html)
  - [ML-DSA keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/ml-dsa.html)
  - [ML-KEM keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/ml-kem.html)
  - [AWS Post-Quantum Cryptography](https://aws.amazon.com/security/post-quantum-cryptography/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_iam as iam, aws_kms as kms


class KmsPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enforce CNSA 2.0 ML-DSA-87 for post-quantum digital signatures
        kms.CfnKey(
            self,
            "MlDsa87SigningKey",
            description="Post-quantum ML-DSA-87 signing key (CNSA 2.0)",
            key_spec="ML_DSA_87",
            key_usage="SIGN_VERIFY",
            enable_key_rotation=False,
        )

        # Enforce CNSA 2.0 ML-KEM-1024 for post-quantum key encapsulation
        kem_policy = iam.PolicyDocument(
            statements=[
                iam.PolicyStatement(
                    sid="AllowRootAccountAdministration",
                    principals=[iam.AccountRootPrincipal()],
                    actions=["kms:*"],
                    resources=["*"],
                ),
                iam.PolicyStatement(
                    sid="EnforceMlKemEncapsulation",
                    principals=[iam.AccountRootPrincipal()],
                    actions=["kms:Encapsulate", "kms:Decapsulate", "kms:GetPublicKey"],
                    resources=["*"],
                    conditions={"StringEquals": {"kms:EncapsulationAlgorithm": "ML_KEM"}},
                ),
            ]
        )

        kms.CfnKey(
            self,
            "MlKem1024Key",
            description="Post-quantum ML-KEM-1024 key encapsulation key (CNSA 2.0)",
            key_spec="ML_KEM_1024",
            key_usage="ENCAPSULATE_DECAPSULATE",
            enable_key_rotation=False,
            key_policy=kem_policy.to_json(),
        )
```
