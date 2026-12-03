# AWS Key Management Service (KMS)

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_KEM_1024` (`ENCAPSULATE_DECAPSULATE`), `ML_DSA_87` (`SIGN_VERIFY`), and `AES-256` key operations (distinct from KMS API TLS transport, where AWS does not document `SecP384r1MLKEM1024`).
- **GovCloud / FIPS:** ML-KEM and ML-DSA keys are backed by FIPS 140-3 Level 3 HSMs. Unresolved AWS doc conflict on GovCloud FIPS API PQ-TLS: the AWS readiness table lists commercial and GovCloud FIPS/non-FIPS endpoints, while KMS Infrastructure Security states GovCloud FIPS endpoints do not support hybrid PQ-TLS.

## Documentation

- **Primary AWS Documentation:** [AWS Key Management Service (KMS) Documentation](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_kms](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_kms.html)
- **PQC Documentation:**
  - [Post-quantum keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html)
  - [Post-quantum TLS in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqtls.html)
  - [Infrastructure security in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/infrastructure-security.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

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

        # Enforce CNSA 2.0 ML-KEM-1024 for post-quantum key encapsulation;
        # the KeySpec itself restricts cryptographic use to ML-KEM-1024, and
        # the explicit Deny enforces kms:EncapsulationAlgorithm == ML_KEM.
        kem_policy = iam.PolicyDocument(
            statements=[
                iam.PolicyStatement(
                    sid="AllowRootAccountAdministration",
                    principals=[iam.AccountRootPrincipal()],
                    actions=["kms:*"],
                    resources=["*"],
                ),
                iam.PolicyStatement(
                    sid="DenyNonMlKemEncapsulation",
                    effect=iam.Effect.DENY,
                    principals=[iam.AnyPrincipal()],
                    actions=["kms:Encapsulate", "kms:Decapsulate"],
                    resources=["*"],
                    conditions={
                        "StringNotEquals": {"kms:EncapsulationAlgorithm": "ML_KEM"}
                    },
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
