# AWS Lambda

- **Score:** 5 — Does not support PQC
- **Category:** Compute
- **CNSA 2.0 Alignment:** No — unconfirmed; Function URL TLS termination and code-signing (via AWS Signer) do not expose PQC enforcement; outbound PQC depends on bundled runtime/SDKs (e.g., AWS SDK CRT / OpenSSL 3.5+).

## Documentation

- **Primary AWS Documentation:** [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_lambda](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_lambda.html)
- **PQC Documentation:** [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
