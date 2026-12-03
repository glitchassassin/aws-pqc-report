# AWS Key Management Service (KMS)

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Security, Identity, & Compliance
- **CNSA 2.0 Alignment:** ⭐ Yes — Supports `ML_KEM_1024` (`ENCAPSULATE_DECAPSULATE`), `ML_DSA_87` (`SIGN_VERIFY`), and `AES-256` key operations (distinct from KMS API TLS transport, where AWS does not document `SecP384r1MLKEM1024`); enforce org-wide via SCP on `kms:KeySpec` and `kms:SigningAlgorithm`.
- **GovCloud / FIPS:** ML-KEM and ML-DSA keys are backed by FIPS 140-3 Level 3 HSMs. Unresolved AWS doc conflict on GovCloud FIPS API PQ-TLS: the AWS readiness table lists commercial and GovCloud FIPS/non-FIPS endpoints, while KMS Infrastructure Security states GovCloud FIPS endpoints do not support hybrid PQ-TLS.

## Documentation

- **Primary AWS Documentation:** [AWS Key Management Service (KMS) Documentation](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_kms](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_kms.html)
- **PQC Documentation:**
  - [Post-quantum keys in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html)
  - [Condition keys for AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html)
  - [Post-quantum TLS in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqtls.html)
  - [Infrastructure security in AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/infrastructure-security.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import (
    Stack,
    aws_iam as iam,
    aws_kms as kms,
    aws_organizations as organizations,
)


class KmsPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        org_target_id: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Create CNSA 2.0 ML-DSA-87 signing key and ML-KEM-1024 key encapsulation key.
        # KeySpec restricts each key to its post-quantum algorithm (L2 kms.KeySpec does
        # not yet expose ML-KEM, so use CfnKey).
        kms.CfnKey(
            self,
            "MlDsa87SigningKey",
            description="Post-quantum ML-DSA-87 signing key (CNSA 2.0)",
            key_spec="ML_DSA_87",
            key_usage="SIGN_VERIFY",
            enable_key_rotation=False,
        )

        kms.CfnKey(
            self,
            "MlKem1024Key",
            description="Post-quantum ML-KEM-1024 key encapsulation key (CNSA 2.0)",
            key_spec="ML_KEM_1024",
            key_usage="ENCAPSULATE_DECAPSULATE",
            enable_key_rotation=False,
        )

        # Enforce CNSA 2.0 KMS key creation org-wide via an Organizations SCP:
        # deny creating classical asymmetric keys while still permitting AES-256
        # symmetric keys, SHA-384/512 HMAC keys, ML-KEM-1024, and ML-DSA-87.
        organizations.CfnPolicy(
            self,
            "EnforcePqcKmsKeysScp",
            name="EnforcePqcKmsKeys",
            description="Deny classical asymmetric KMS key creation and non-ML-DSA signing",
            type="SERVICE_CONTROL_POLICY",
            target_ids=[org_target_id],
            content=iam.PolicyDocument(
                statements=[
                    iam.PolicyStatement(
                        sid="DenyClassicalAsymmetricKmsKeys",
                        effect=iam.Effect.DENY,
                        actions=["kms:CreateKey"],
                        resources=["*"],
                        conditions={
                            "StringNotEquals": {
                                "kms:KeySpec": [
                                    "SYMMETRIC_DEFAULT",
                                    "HMAC_384",
                                    "HMAC_512",
                                    "ML_KEM_1024",
                                    "ML_DSA_87",
                                ]
                            }
                        },
                    ),
                    iam.PolicyStatement(
                        sid="DenyNonMlDsaSigningAlgorithm",
                        effect=iam.Effect.DENY,
                        actions=["kms:Sign", "kms:Verify"],
                        resources=["*"],
                        conditions={
                            "StringNotEquals": {
                                "kms:SigningAlgorithm": "ML_DSA_SHAKE_256"
                            }
                        },
                    ),
                ]
            ).to_json(),
        )
```
