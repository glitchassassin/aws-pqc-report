# Amazon RDS for PostgreSQL

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** No — RDS for PostgreSQL 18 allowlists hybrid ML-KEM-768 groups (`X25519MLKEM768`, `SecP256r1MLKEM768`) in `ssl_groups`; `ML-KEM-1024` is not allowlisted.
- **GovCloud / FIPS:** Requires PostgreSQL 18+ and ML-KEM-capable TLS 1.3 clients; GovCloud/FIPS parity for PostgreSQL 18 `ssl_groups` is undocumented.

## Documentation

- **Primary AWS Documentation:** [Amazon RDS for PostgreSQL Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_PostgreSQL.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rds](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rds.html)
- **PQC Documentation:**
  - [Using SSL with a PostgreSQL DB instance](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/PostgreSQL.Concepts.General.SSL.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_ec2 as ec2, aws_rds as rds


class RdsPostgresPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enforce TLS 1.3 + documented hybrid ML-KEM-768 groups (no classical-only fallback).
        # RDS for PostgreSQL 18 allowlists: X25519MLKEM768, SecP256r1MLKEM768,
        # X25519, prime256v1, secp384r1 (ML-KEM-1024 is not in the allowlist).
        param_group = rds.CfnDBParameterGroup(
            self,
            "Postgres18PqcParamGroup",
            family="postgres18",
            description="Enforce TLS 1.3 with hybrid ML-KEM-768 on RDS for PostgreSQL 18",
            parameters={
                "rds.force_ssl": "1",
                "ssl_min_protocol_version": "TLSv1.3",
                "ssl_groups": "X25519MLKEM768:SecP256r1MLKEM768",
            },
        )

        subnet_group = rds.SubnetGroup(
            self,
            "DbSubnets",
            description="Private subnets for RDS PostgreSQL 18",
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS),
        )

        rds.CfnDBInstance(
            self,
            "Postgres18PqcInstance",
            engine="postgres",
            engine_version="18.1",
            db_instance_class="db.r7g.large",
            allocated_storage="100",
            storage_encrypted=True,
            db_subnet_group_name=subnet_group.subnet_group_name,
            db_parameter_group_name=param_group.ref,
            manage_master_user_password=True,
            master_username="postgres",
        )
```
