# Amazon API Gateway (REST APIs)

- **Score:** 4 — Can be configured to support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Enhanced policies `SecurityPolicy_TLS13_1_2_FIPS_PQ_2025_09` and `SecurityPolicy_TLS13_1_2_FIPS_PFS_PQ_2025_09` support FIPS hybrid ML-KEM including `SecP384r1MLKEM1024` (with classical fallback).
- **GovCloud / FIPS:** FIPS PQ policies (`*_FIPS_PQ_*`) are available for Regional and Private endpoints; requires `EndpointAccessMode` (`STRICT` or `BASIC`).

## Documentation

- **Primary AWS Documentation:** [Amazon API Gateway (REST APIs) Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_apigateway](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_apigateway.html)
- **PQC Documentation:**
  - [Security policies in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)

## Python CDK v2 — Support PQC

```python
from constructs import Construct
from aws_cdk import Stack, aws_apigateway as apigateway


class ApiGatewayRestPqcStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        certificate_arn: str,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # Configure enhanced FIPS + hybrid post-quantum TLS policy on a custom domain
        # (EndpointAccessMode is required for SecurityPolicy_* policies)
        apigateway.CfnDomainNameV2(
            self,
            "PqcApiCustomDomain",
            domain_name="api.example.com",
            certificate_arn=certificate_arn,
            security_policy="SecurityPolicy_TLS13_1_2_FIPS_PQ_2025_09",
            endpoint_access_mode="STRICT",
            endpoint_configuration=apigateway.CfnDomainNameV2.EndpointConfigurationProperty(
                types=["REGIONAL"],
            ),
        )
```
