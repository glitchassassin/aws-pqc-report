# Amazon CloudFront

- **Score:** 3 — Supports PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** No — viewer-to-edge TLS 1.3 supports hybrid ML-KEM-768 only (`X25519MLKEM768`, `SecP256r1MLKEM768`) with classical fallback; origin-side PQ-TLS is not yet documented.
- **GovCloud / FIPS:** Commercial global edge service (unavailable in AWS GovCloud (US)).

## Documentation

- **Primary AWS Documentation:** [Amazon CloudFront Documentation](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudfront](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudfront.html)
- **PQC Documentation:**
  - [Supported protocols and ciphers between viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html)
  - [CloudFront-Viewer-TLS-Details header](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/adding-cloudfront-headers.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/aws-pq-readiness-confidentiality/)
