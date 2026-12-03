# Amazon Aurora PostgreSQL

- **Score:** 2 — Can be configured to enforce PQC
- **Category:** Databases
- **CNSA 2.0 Alignment:** ⭐ Yes — Aurora PostgreSQL 18+ supports `ssl_groups` with `SecP384r1MLKEM1024` over TLS 1.3 (`ssl_min_protocol_version=TLSv1.3`, `rds.force_ssl=1`).
- **GovCloud / FIPS:** Requires Aurora PostgreSQL 18 or later and ML-KEM-capable PostgreSQL clients; verify Aurora PG 18 availability in AWS GovCloud (US).

## Documentation

- **Primary AWS Documentation:** [Amazon Aurora PostgreSQL Documentation](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.AuroraPostgreSQL.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_rds](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_rds.html)
- **PQC Documentation:**
  - [Securing Aurora PostgreSQL data with SSL/TLS](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.Security.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)

## Python CDK v2 — Enforce PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_ec2 as ec2, aws_rds as rds


class AuroraPostgresPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Enforce TLS 1.3 + CNSA 2.0 hybrid ML-KEM-1024 (no classical-only fallback groups)
        cluster_param_group = rds.CfnDBClusterParameterGroup(
            self,
            "AuroraPostgres18PqcParamGroup",
            family="aurora-postgresql18",
            description="Enforce TLS 1.3 with SecP384r1MLKEM1024 on Aurora PostgreSQL 18",
            parameters={
                "rds.force_ssl": "1",
                "ssl_min_protocol_version": "TLSv1.3",
                "ssl_groups": "SecP384r1MLKEM1024",
            },
        )

        subnet_group = rds.SubnetGroup(
            self,
            "AuroraSubnets",
            description="Private subnets for Aurora PostgreSQL 18",
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(subnet_type=ec2.SubnetType.PRIVATE_WITH_EGRESS),
        )

        cluster = rds.CfnDBCluster(
            self,
            "AuroraPostgres18PqcCluster",
            engine="aurora-postgresql",
            engine_version="18.1",
            storage_encrypted=True,
            db_subnet_group_name=subnet_group.subnet_group_name,
            db_cluster_parameter_group_name=cluster_param_group.ref,
            manage_master_user_password=True,
            master_username="postgres",
        )

        rds.CfnDBInstance(
            self,
            "AuroraPostgres18Writer",
            engine="aurora-postgresql",
            db_instance_class="db.r7g.large",
            db_cluster_identifier=cluster.ref,
        )
```
