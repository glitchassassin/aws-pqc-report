# Amazon API Gateway (HTTP & WebSocket APIs)

- **Score:** 5 — Does not support PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** No — API Gateway v2 HTTP/WebSocket custom domain mappings (`apigatewayv2`) rely on legacy `TLS_1_2` policy compatibility rather than `SecurityPolicy_TLS13_*_PQ_*` policies.

## Documentation

- **Primary AWS Documentation:** [Amazon API Gateway (HTTP & WebSocket APIs) Documentation](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_apigatewayv2](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_apigatewayv2.html)
- **PQC Documentation:** [Security policies in API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-security-policies.html)
