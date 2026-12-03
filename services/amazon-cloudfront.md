# Amazon CloudFront

- **Score:** 3 — Supports PQC
- **Category:** Networking & Content Delivery
- **CNSA 2.0 Alignment:** ⭐ Yes — Viewer-to-edge TLS 1.3 connections support `SecP384r1MLKEM1024` (alongside `X25519MLKEM768` and `SecP256r1MLKEM768`) across existing policies; `TLSv1.3_2025` restricts connections to TLS 1.3 (classical TLS 1.3 fallback remains permitted).
- **GovCloud / FIPS:** CloudFront is a global commercial edge service (not available inside AWS GovCloud (US) partition); origin-to-CloudFront PQ support depends on origin TLS configuration.

## Documentation

- **Primary AWS Documentation:** [Amazon CloudFront Documentation](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Introduction.html)
- **AWS CDK v2 (Python) Documentation:** [aws_cdk.aws_cloudfront](https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudfront.html)
- **PQC Documentation:**
  - [Supported protocols and ciphers between viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html)
  - [CloudFront-Viewer-TLS-Details header](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/adding-cloudfront-headers.html)
  - [AWS Support for Post-Quantum Confidentiality](https://aws.amazon.com/security/post-quantum-cryptography/support-for-post-quantum-confidentiality/)
