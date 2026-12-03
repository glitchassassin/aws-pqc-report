# Amazon OpenSearch Service

- **Score:** 4 — Can be configured to support PQC
- **Category:** Analytics
- **CNSA 2.0 Alignment:** No — `Policy-Min-TLS-1-2-FIPS-PQ-2026-10` supports FIPS and hybrid PQ TLS 1.2/1.3 with classical fallback; exact PQ key-exchange groups are undocumented.
- **GovCloud / FIPS:** FIPS PQ policy `Policy-Min-TLS-1-2-FIPS-PQ-2026-10` is documented in the API/CloudFormation schema; GovCloud rollout parity is undocumented.

## Documentation

- **Primary AWS Documentation:** [Amazon OpenSearch Service Documentation](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/what-is.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_opensearchservice](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_opensearchservice.html)
- **PQC Documentation:**
  - [OpenSearch API: DomainEndpointOptions](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_DomainEndpointOptions.html)
  - [CloudFormation: DomainEndpointOptions](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-opensearchservice-domain-domainendpointoptions.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_opensearchservice as opensearch


class OpenSearchPqcStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        domain = opensearch.Domain(
            self,
            "PqcOpenSearchDomain",
            version=opensearch.EngineVersion.OPENSEARCH_2_17,
            enforce_https=True,
            node_to_node_encryption=True,
            encryption_at_rest=opensearch.EncryptionAtRestOptions(enabled=True),
        )

        # Override TLSSecurityPolicy to enable FIPS + hybrid post-quantum TLS 1.2/1.3
        cfn_domain = domain.node.default_child
        assert isinstance(cfn_domain, opensearch.CfnDomain)
        cfn_domain.add_property_override(
            "DomainEndpointOptions.TLSSecurityPolicy",
            "Policy-Min-TLS-1-2-FIPS-PQ-2026-10",
        )
```
