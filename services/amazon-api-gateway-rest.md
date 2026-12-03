# Amazon API Gateway (REST APIs)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** No — enhanced policies (`SecurityPolicy_TLS13_1_2_FIPS_PFS_PQ_2025_09`, `SecurityPolicy_TLS13_1_2_PFS_PQ_2025_09`, `SecurityPolicy_TLS13_1_2_PQ_2025_09`) prefer hybrid PQ key exchange with classical fallback; AWS's policy table does not document `ML-KEM-1024`.
- **GovCloud / FIPS:** Requires `EndpointAccessMode` (`STRICT` or `BASIC`); Regional custom domains use `AWS::ApiGateway::DomainName` (`CfnDomainName`), while Private custom domains use `AWS::ApiGateway::DomainNameV2`. GovCloud parity is undocumented.

## Documentation

- **Primary AWS Documentation:** [Amazon API Gateway (REST APIs) Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_apigateway](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_apigateway.html)
- **PQC Documentation:**
  - [API Gateway security policies list](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies-list.html)
  - [Security policies in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_apigateway as apigateway


class ApiGatewayRestPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        regional_certificate_arn: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Configure enhanced FIPS + PFS + hybrid PQ TLS policy on a Regional custom domain.
        # Use CfnDomainName (not private-only CfnDomainNameV2) for Regional endpoints;
        # EndpointAccessMode is required for SecurityPolicy_* policies.
        # Map your REST API to this custom domain (e.g., via CfnBasePathMapping) and
        # disable the default execute-api endpoint (which defaults to TLS_1_0).
        apigateway.CfnDomainName(
            self,
            "PqcApiCustomDomain",
            domain_name="api.example.com",
            regional_certificate_arn=regional_certificate_arn,
            security_policy="SecurityPolicy_TLS13_1_2_FIPS_PFS_PQ_2025_09",
            endpoint_access_mode="STRICT",
            endpoint_configuration=apigateway.CfnDomainName.EndpointConfigurationProperty(
                types=["REGIONAL"],
            ),
        )
```
