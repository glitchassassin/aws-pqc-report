# Amazon EC2 Auto Scaling

- **Score:** 3 — Supports PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** No — control-plane API endpoints support hybrid ML-KEM PQ-TLS (with CloudTrail `tlsDetails.keyExchange` visibility); configure workload PQ on EC2/ALB/NLB separately.
- **GovCloud / FIPS:** Control-plane hybrid PQ-TLS documented in commercial and AWS GovCloud (US) Regions with FIPS as applicable.

## Documentation

- **Primary AWS Documentation:** [Amazon EC2 Auto Scaling Documentation](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_autoscaling](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_autoscaling.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
