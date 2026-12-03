# Amazon Elastic Container Service (ECS)

- **Score:** 5 — Does not support PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** No — unconfirmed; service control plane / Service Connect TLS does not expose native PQC policies; front with ALB/NLB PQ policies and bundle PQ-capable libraries in container images.

## Documentation

- **Primary AWS Documentation:** [Amazon Elastic Container Service (ECS) Documentation](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_ecs](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_ecs.html)
- **PQC Documentation:** None (service-specific PQC documentation not published)
