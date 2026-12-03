# AWS Post-Quantum Cryptography (PQC) Configuration Report

The [NSA released guidance](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF) on Dec 1st, 2026, urging organizations to push towards post-quantum cryptography, ideally the Commercial National Security Algorithm Suite 2.0 (CNSA 2.0).

Below, we track which AWS services enforce or support post-quantum encryption (at least NIST-standardized PQC such as ML-KEM-768 / ML-DSA, with a ⭐ for CNSA 2.0). Click through for more details, links to documentation, and, where configuration is required, sample CDK configurations.

This report was compiled Dec 3rd, 2026. Findings are based on AWS documentation alone, and have not been tested.

| Score | Meaning |
| --- | --- |
| 1 | Enforces post-quantum cryptography |
| 2 | Can be configured to enforce PQC |
| 3 | Supports PQC |
| 4 | Can be configured to support PQC |
| 5 | Does not support PQC |
| 6 | PQC is not relevant |
| ⭐ | Aligned with CNSA 2.0 parameters (`ML-KEM-1024`, `ML-DSA-87`, `AES-256`, `SHA-384`/`512`) |

| AWS Service | Category | Score | CNSA 2.0 |
| --- | --- | --- | --- |
| [Amazon Aurora PostgreSQL](services/amazon-aurora-postgresql.md) | Databases | 2 — Can be configured to enforce PQC | — |
| [Amazon RDS for PostgreSQL](services/amazon-rds-for-postgresql.md) | Databases | 2 — Can be configured to enforce PQC | — |
| [AWS IAM Roles Anywhere](services/aws-iam-roles-anywhere.md) | Security, Identity, & Compliance | 2 — Can be configured to enforce PQC | ⭐ |
| [AWS Key Management Service (KMS)](services/aws-kms.md) | Security, Identity, & Compliance | 2 — Can be configured to enforce PQC | ⭐ |
| [AWS Private Certificate Authority (Private CA)](services/aws-private-ca.md) | Security, Identity, & Compliance | 2 — Can be configured to enforce PQC | ⭐ |
| [AWS Site-to-Site VPN](services/aws-site-to-site-vpn.md) | Networking & Content Delivery | 2 — Can be configured to enforce PQC | ⭐ |
| [Amazon Application Recovery Controller (ARC)](services/amazon-route-53-arc.md) | Networking & Content Delivery | 3 — Supports PQC | — |
| [Amazon Aurora MySQL](services/amazon-aurora-mysql.md) | Databases | 3 — Supports PQC | — |
| [Amazon CloudFront](services/amazon-cloudfront.md) | Networking & Content Delivery | 3 — Supports PQC | — |
| [Amazon CloudWatch Omni](services/amazon-cloudwatch-omni.md) | Management & Governance | 3 — Supports PQC | — |
| [Amazon CodeGuru Profiler](services/amazon-codeguru-profiler.md) | Developer Tools | 3 — Supports PQC | — |
| [Amazon Cognito](services/amazon-cognito.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [Amazon Comprehend](services/amazon-comprehend.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Connect (Connect Customer)](services/amazon-connect.md) | Business Applications & End User Computing | 3 — Supports PQC | — |
| [Amazon Connect Health](services/amazon-connect-health.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Corretto](services/amazon-corretto.md) | Developer Tools | 3 — Supports PQC | — |
| [Amazon DocumentDB (with MongoDB compatibility)](services/amazon-documentdb.md) | Databases | 3 — Supports PQC | ⭐ |
| [Amazon DynamoDB](services/amazon-dynamodb.md) | Databases | 3 — Supports PQC | — |
| [Amazon EC2 Auto Scaling](services/amazon-ec2-auto-scaling.md) | Compute | 3 — Supports PQC | — |
| [Amazon EC2 Instance Connect](services/amazon-ec2-instance-connect.md) | Compute | 3 — Supports PQC | — |
| [Amazon Elastic Block Store (EBS)](services/amazon-ebs.md) | Storage | 3 — Supports PQC | — |
| [Amazon Elastic Container Registry (ECR)](services/amazon-ecr.md) | Compute | 3 — Supports PQC | — |
| [Amazon Elastic File System (EFS)](services/amazon-efs.md) | Storage | 3 — Supports PQC | — |
| [Amazon ElastiCache](services/amazon-elasticache.md) | Databases | 3 — Supports PQC | — |
| [Amazon EventBridge](services/amazon-eventbridge.md) | Application Integration | 3 — Supports PQC | — |
| [Amazon Fraud Detector](services/amazon-fraud-detector.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon FSx for Lustre](services/amazon-fsx-lustre.md) | Storage | 3 — Supports PQC | — |
| [Amazon FSx for NetApp ONTAP](services/amazon-fsx-ontap.md) | Storage | 3 — Supports PQC | — |
| [Amazon FSx for OpenZFS](services/amazon-fsx-openzfs.md) | Storage | 3 — Supports PQC | — |
| [Amazon FSx for Windows File Server](services/amazon-fsx-windows.md) | Storage | 3 — Supports PQC | — |
| [Amazon GameLift Servers](services/amazon-gamelift.md) | Game Tech | 3 — Supports PQC | — |
| [Amazon GameLift Streams](services/amazon-gamelift-streams.md) | Game Tech | 3 — Supports PQC | — |
| [Amazon Interactive Video Service (IVS)](services/amazon-ivs.md) | Media Services | 3 — Supports PQC | — |
| [Amazon Keyspaces (for Apache Cassandra)](services/amazon-keyspaces.md) | Databases | 3 — Supports PQC | — |
| [Amazon Kinesis Data Streams](services/amazon-kinesis-data-streams.md) | Analytics | 3 — Supports PQC | — |
| [Amazon Lightsail](services/amazon-lightsail.md) | Compute | 3 — Supports PQC | — |
| [Amazon Macie](services/amazon-macie.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [Amazon Managed Service for Apache Flink](services/amazon-managed-service-for-apache-flink.md) | Analytics | 3 — Supports PQC | — |
| [Amazon Nova](services/amazon-nova.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Polly](services/amazon-polly.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Q Business](services/amazon-q-business.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Q Developer](services/amazon-q-developer.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon RDS for MariaDB](services/amazon-rds-for-mariadb.md) | Databases | 3 — Supports PQC | — |
| [Amazon RDS for MySQL](services/amazon-rds-for-mysql.md) | Databases | 3 — Supports PQC | — |
| [Amazon S3 Access Points](services/amazon-s3-access-points.md) | Storage | 3 — Supports PQC | — |
| [Amazon S3 Express One Zone](services/amazon-s3-express-one-zone.md) | Storage | 3 — Supports PQC | — |
| [Amazon S3 Glacier](services/amazon-s3-glacier.md) | Storage | 3 — Supports PQC | — |
| [Amazon S3 Tables](services/amazon-s3-tables.md) | Storage | 3 — Supports PQC | — |
| [Amazon S3 Transfer Acceleration](services/amazon-s3-transfer-acceleration.md) | Storage | 3 — Supports PQC | — |
| [Amazon S3 Vectors](services/amazon-s3-vectors.md) | Storage | 3 — Supports PQC | — |
| [Amazon Simple Notification Service (SNS)](services/amazon-sns.md) | Application Integration | 3 — Supports PQC | — |
| [Amazon Simple Queue Service (SQS)](services/amazon-sqs.md) | Application Integration | 3 — Supports PQC | — |
| [Amazon Simple Storage Service (S3)](services/amazon-s3.md) | Storage | 3 — Supports PQC | — |
| [Amazon Simple Workflow Service (SWF)](services/amazon-swf.md) | Application Integration | 3 — Supports PQC | — |
| [Amazon Textract](services/amazon-textract.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Translate](services/amazon-translate.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [Amazon Verified Permissions](services/amazon-verified-permissions.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [Amazon WorkSpaces](services/amazon-workspaces.md) | Business Applications & End User Computing | 3 — Supports PQC | — |
| [Amazon WorkSpaces Applications (formerly AppStream 2.0)](services/amazon-appstream-2.md) | Business Applications & End User Computing | 3 — Supports PQC | — |
| [Amazon WorkSpaces Thin Client](services/amazon-workspaces-thin-client.md) | Business Applications & End User Computing | 3 — Supports PQC | — |
| [AWS Application Auto Scaling](services/aws-application-auto-scaling.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS Application Migration Service (MGN)](services/aws-mgn.md) | Migration & Transfer | 3 — Supports PQC | — |
| [AWS AppSync](services/aws-appsync.md) | Frontend Web & Mobile | 3 — Supports PQC | — |
| [AWS Auto Scaling](services/aws-auto-scaling.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS B2B Data Interchange](services/aws-b2b-data-interchange.md) | Application Integration | 3 — Supports PQC | — |
| [AWS Certificate Manager (ACM)](services/aws-acm.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Clean Rooms](services/aws-clean-rooms.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Clean Rooms ML](services/aws-clean-rooms-ml.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [AWS Cloud Control API](services/aws-cloud-control-api.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS Cloud Map](services/aws-cloud-map.md) | Networking & Content Delivery | 3 — Supports PQC | — |
| [AWS CloudFormation](services/aws-cloudformation.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS CodeArtifact](services/aws-codeartifact.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS CodeBuild](services/aws-codebuild.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS CodeCommit](services/aws-codecommit.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS CodeDeploy](services/aws-codedeploy.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS CodePipeline](services/aws-codepipeline.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS Command Line Interface (AWS CLI)](services/aws-cli.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS Config](services/aws-config.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS Database Migration Service (DMS)](services/aws-dms.md) | Migration & Transfer | 3 — Supports PQC | — |
| [AWS Deadline Cloud](services/aws-deadline-cloud.md) | Media Services | 3 — Supports PQC | — |
| [AWS Device Farm](services/aws-device-farm.md) | Frontend Web & Mobile | 3 — Supports PQC | — |
| [AWS Direct Connect](services/aws-direct-connect.md) | Networking & Content Delivery | 3 — Supports PQC | — |
| [AWS Elemental Inference](services/aws-elemental-inference.md) | Media Services | 3 — Supports PQC | — |
| [AWS Elemental MediaConnect](services/aws-elemental-mediaconnect.md) | Media Services | 3 — Supports PQC | — |
| [AWS End User Messaging](services/aws-end-user-messaging.md) | Business Applications & End User Computing | 3 — Supports PQC | — |
| [AWS Entity Resolution](services/aws-entity-resolution.md) | Analytics | 3 — Supports PQC | — |
| [AWS Firewall Manager](services/aws-firewall-manager.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Ground Station](services/aws-ground-station.md) | Satellite | 3 — Supports PQC | — |
| [AWS Health](services/aws-health.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS HealthImaging](services/aws-healthimaging.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [AWS HealthOmics](services/aws-healthomics.md) | Machine Learning & Generative AI | 3 — Supports PQC | — |
| [AWS IAM Identity Center](services/aws-iam-identity-center.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Identity and Access Management (IAM)](services/aws-iam.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Invoicing](services/aws-invoicing.md) | Cloud Financial Management | 3 — Supports PQC | — |
| [AWS Mainframe Modernization](services/aws-mainframe-modernization.md) | Migration & Transfer | 3 — Supports PQC | — |
| [AWS Marketplace](services/aws-marketplace.md) | Cloud Financial Management | 3 — Supports PQC | — |
| [AWS Network Firewall](services/aws-network-firewall.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Organizations](services/aws-organizations.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS Parallel Computing Service (PCS)](services/aws-pcs.md) | Compute | 3 — Supports PQC | — |
| [AWS Payment Cryptography](services/aws-payment-cryptography.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS SDKs and Tools](services/aws-sdks-and-tools.md) | Developer Tools | 3 — Supports PQC | — |
| [AWS Secrets Manager](services/aws-secrets-manager.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Security Incident Response](services/aws-security-incident-response.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Security Token Service (STS)](services/aws-sts.md) | Security, Identity, & Compliance | 3 — Supports PQC | — |
| [AWS Service Quotas](services/aws-service-quotas.md) | Management & Governance | 3 — Supports PQC | — |
| [AWS Snow Family](services/aws-snow-family.md) | Migration & Transfer | 3 — Supports PQC | — |
| [Amazon API Gateway (REST APIs)](services/amazon-api-gateway-rest.md) | Networking & Content Delivery | 4 — Can be configured to support PQC | — |
| [Amazon EC2](services/amazon-ec2.md) | Compute | 4 — Can be configured to support PQC | ⭐ |
| [Amazon OpenSearch Service](services/amazon-opensearch-service.md) | Analytics | 4 — Can be configured to support PQC | — |
| [AWS CloudHSM](services/aws-cloudhsm.md) | Security, Identity, & Compliance | 4 — Can be configured to support PQC | ⭐ |
| [AWS Transfer Family (SFTP)](services/aws-transfer-family-sftp.md) | Migration & Transfer | 4 — Can be configured to support PQC | ⭐ |
| [Elastic Load Balancing — Application Load Balancer (ALB)](services/aws-alb.md) | Networking & Content Delivery | 4 — Can be configured to support PQC | ⭐ |
| [Elastic Load Balancing — Network Load Balancer (NLB)](services/aws-nlb.md) | Networking & Content Delivery | 4 — Can be configured to support PQC | ⭐ |
| [Amazon API Gateway (HTTP & WebSocket APIs)](services/amazon-api-gateway-http-websocket.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [Amazon AppFlow](services/amazon-appflow.md) | Application Integration | 5 — Does not support PQC | — |
| [Amazon Athena](services/amazon-athena.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Augmented AI (A2I)](services/amazon-a2i.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Aurora DSQL](services/amazon-aurora-dsql.md) | Databases | 5 — Does not support PQC | — |
| [Amazon Bedrock](services/amazon-bedrock.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Bedrock AgentCore](services/amazon-bedrock-agentcore.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Braket](services/amazon-braket.md) | Quantum Technologies | 5 — Does not support PQC | — |
| [Amazon Chime SDK](services/amazon-chime-sdk.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [Amazon CloudWatch](services/amazon-cloudwatch.md) | Management & Governance | 5 — Does not support PQC | — |
| [Amazon CloudWatch Logs](services/amazon-cloudwatch-logs.md) | Management & Governance | 5 — Does not support PQC | — |
| [Amazon CodeCatalyst](services/amazon-codecatalyst.md) | Developer Tools | 5 — Does not support PQC | — |
| [Amazon Comprehend Medical](services/amazon-comprehend-medical.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Data Firehose](services/amazon-data-firehose.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon DataZone](services/amazon-datazone.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon DCV](services/amazon-dcv.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [Amazon DynamoDB Accelerator (DAX)](services/amazon-dax.md) | Databases | 5 — Does not support PQC | — |
| [Amazon ECS Anywhere](services/amazon-ecs-anywhere.md) | Compute | 5 — Does not support PQC | — |
| [Amazon EKS Anywhere](services/amazon-eks-anywhere.md) | Compute | 5 — Does not support PQC | — |
| [Amazon Elastic Container Service (ECS)](services/amazon-ecs.md) | Compute | 5 — Does not support PQC | — |
| [Amazon Elastic Kubernetes Service (EKS)](services/amazon-eks.md) | Compute | 5 — Does not support PQC | — |
| [Amazon Elastic VMware Service (EVS)](services/amazon-evs.md) | Compute | 5 — Does not support PQC | — |
| [Amazon EMR](services/amazon-emr.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon EMR on EKS](services/amazon-emr-on-eks.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon EMR Serverless](services/amazon-emr-serverless.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Kendra](services/amazon-kendra.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Kinesis Video Streams](services/amazon-kinesis-video-streams.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Lex](services/amazon-lex.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Location Service](services/amazon-location-service.md) | Frontend Web & Mobile | 5 — Does not support PQC | — |
| [Amazon Managed Blockchain (AMB)](services/amazon-managed-blockchain.md) | Blockchain | 5 — Does not support PQC | — |
| [Amazon Managed Grafana](services/amazon-managed-grafana.md) | Management & Governance | 5 — Does not support PQC | — |
| [Amazon Managed Service for Prometheus](services/amazon-managed-prometheus.md) | Management & Governance | 5 — Does not support PQC | — |
| [Amazon Managed Streaming for Apache Kafka (MSK)](services/amazon-msk.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Managed Workflows for Apache Airflow (MWAA)](services/amazon-mwaa.md) | Application Integration | 5 — Does not support PQC | — |
| [Amazon MemoryDB](services/amazon-memorydb.md) | Databases | 5 — Does not support PQC | — |
| [Amazon MQ](services/amazon-mq.md) | Application Integration | 5 — Does not support PQC | — |
| [Amazon Neptune](services/amazon-neptune.md) | Databases | 5 — Does not support PQC | — |
| [Amazon Neptune Analytics](services/amazon-neptune-analytics.md) | Databases | 5 — Does not support PQC | — |
| [Amazon Nova Act](services/amazon-nova-act.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon OpenSearch Ingestion](services/amazon-opensearch-ingestion.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon OpenSearch Serverless](services/amazon-opensearch-serverless.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Personalize](services/amazon-personalize.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Pinpoint](services/amazon-pinpoint.md) | Frontend Web & Mobile | 5 — Does not support PQC | — |
| [Amazon RDS (Oracle, SQL Server, Db2)](services/amazon-rds-other-engines.md) | Databases | 5 — Does not support PQC | — |
| [Amazon RDS Custom](services/amazon-rds-custom.md) | Databases | 5 — Does not support PQC | — |
| [Amazon RDS Proxy](services/amazon-rds-proxy.md) | Databases | 5 — Does not support PQC | — |
| [Amazon Redshift](services/amazon-redshift.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Redshift Serverless](services/amazon-redshift-serverless.md) | Analytics | 5 — Does not support PQC | — |
| [Amazon Rekognition](services/amazon-rekognition.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Route 53](services/amazon-route-53.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [Amazon Route 53 Resolver](services/amazon-route-53-resolver.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [Amazon S3 Multi-Region Access Points](services/amazon-s3-multi-region-access-points.md) | Storage | 5 — Does not support PQC | — |
| [Amazon S3 Object Lambda](services/amazon-s3-object-lambda.md) | Storage | 5 — Does not support PQC | — |
| [Amazon S3 Outposts](services/amazon-s3-outposts.md) | Storage | 5 — Does not support PQC | — |
| [Amazon SageMaker AI](services/amazon-sagemaker-ai.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon SageMaker Unified Studio](services/amazon-sagemaker-unified-studio.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon Simple Email Service (SES)](services/amazon-ses.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [Amazon Timestream](services/amazon-timestream.md) | Databases | 5 — Does not support PQC | — |
| [Amazon Transcribe](services/amazon-transcribe.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [Amazon VPC Lattice](services/amazon-vpc-lattice.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [Amazon WorkMail](services/amazon-workmail.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [Amazon WorkSpaces Secure Browser](services/amazon-workspaces-secure-browser.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [AWS Agent Registry](services/aws-agent-registry.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [AWS Amplify](services/aws-amplify.md) | Frontend Web & Mobile | 5 — Does not support PQC | — |
| [AWS App Runner](services/aws-app-runner.md) | Compute | 5 — Does not support PQC | — |
| [AWS App Studio](services/aws-app-studio.md) | Developer Tools | 5 — Does not support PQC | — |
| [AWS AppFabric](services/aws-appfabric.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [AWS Client VPN](services/aws-client-vpn.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [AWS CloudTrail](services/aws-cloudtrail.md) | Management & Governance | 5 — Does not support PQC | — |
| [AWS CodeConnections](services/aws-codeconnections.md) | Developer Tools | 5 — Does not support PQC | — |
| [AWS Data Exchange](services/aws-data-exchange.md) | Analytics | 5 — Does not support PQC | — |
| [AWS Database Encryption SDK (DynamoDB Encryption Client)](services/amazon-dynamodb-encryption-client.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS DataSync](services/aws-datasync.md) | Migration & Transfer | 5 — Does not support PQC | — |
| [AWS Directory Service](services/aws-directory-service.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Elastic Beanstalk](services/aws-elastic-beanstalk.md) | Compute | 5 — Does not support PQC | — |
| [AWS Elastic Disaster Recovery (DRS)](services/aws-drs.md) | Storage | 5 — Does not support PQC | — |
| [AWS Elemental MediaLive](services/aws-elemental-medialive.md) | Media Services | 5 — Does not support PQC | — |
| [AWS Elemental MediaPackage](services/aws-elemental-mediapackage.md) | Media Services | 5 — Does not support PQC | — |
| [AWS Elemental MediaTailor](services/aws-elemental-mediatailor.md) | Media Services | 5 — Does not support PQC | — |
| [AWS Encryption SDK](services/aws-encryption-sdk.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Fargate](services/aws-fargate.md) | Compute | 5 — Does not support PQC | — |
| [AWS Glue](services/aws-glue.md) | Analytics | 5 — Does not support PQC | — |
| [AWS Glue DataBrew](services/aws-glue-databrew.md) | Analytics | 5 — Does not support PQC | — |
| [AWS HealthLake](services/aws-healthlake.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [AWS HealthScribe](services/aws-healthscribe.md) | Machine Learning & Generative AI | 5 — Does not support PQC | — |
| [AWS Interconnect](services/aws-interconnect.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [AWS IoT Core](services/aws-iot-core.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT Core for Amazon Sidewalk](services/aws-iot-core-sidewalk.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT Core for LoRaWAN](services/aws-iot-core-lorawan.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT Device Management](services/aws-iot-device-management.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT ExpressLink](services/aws-iot-expresslink.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT FleetWise](services/aws-iot-fleetwise.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT Greengrass](services/aws-iot-greengrass.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT SiteWise](services/aws-iot-sitewise.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS IoT TwinMaker](services/aws-iot-twinmaker.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [AWS KMS Custom Key Store (CloudHSM)](services/aws-kms-custom-key-store.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS KMS External Key Store (XKS)](services/aws-kms-xks.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Lake Formation](services/aws-lake-formation.md) | Analytics | 5 — Does not support PQC | — |
| [AWS Lambda](services/aws-lambda.md) | Compute | 5 — Does not support PQC | — |
| [AWS Management Console](services/aws-management-console.md) | Management & Governance | 5 — Does not support PQC | — |
| [AWS Nitro Enclaves](services/aws-nitro-enclaves.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Private CA Connector for Active Directory](services/aws-pca-connector-ad.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Private CA Connector for SCEP](services/aws-pca-connector-scep.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Quick Sight (formerly Amazon QuickSight)](services/amazon-quicksight.md) | Analytics | 5 — Does not support PQC | — |
| [AWS Signer](services/aws-signer.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Storage Gateway](services/aws-storage-gateway.md) | Storage | 5 — Does not support PQC | — |
| [AWS Systems Manager](services/aws-systems-manager.md) | Management & Governance | 5 — Does not support PQC | — |
| [AWS Systems Manager Parameter Store](services/aws-ssm-parameter-store.md) | Management & Governance | 5 — Does not support PQC | — |
| [AWS Systems Manager Session Manager](services/aws-ssm-session-manager.md) | Management & Governance | 5 — Does not support PQC | — |
| [AWS Telco Network Builder (TNB)](services/aws-tnb.md) | Telecom | 5 — Does not support PQC | — |
| [AWS Transfer Family AS2](services/aws-transfer-family-as2.md) | Migration & Transfer | 5 — Does not support PQC | — |
| [AWS Transfer Family FTPS](services/aws-transfer-family-ftps.md) | Migration & Transfer | 5 — Does not support PQC | — |
| [AWS Transfer Family Web Apps](services/aws-transfer-family-web-apps.md) | Migration & Transfer | 5 — Does not support PQC | — |
| [AWS Verified Access](services/aws-verified-access.md) | Security, Identity, & Compliance | 5 — Does not support PQC | — |
| [AWS Wickr](services/aws-wickr.md) | Business Applications & End User Computing | 5 — Does not support PQC | — |
| [Elastic Load Balancing — Classic Load Balancer (CLB)](services/aws-clb.md) | Networking & Content Delivery | 5 — Does not support PQC | — |
| [FreeRTOS](services/freertos.md) | Internet of Things (IoT) | 5 — Does not support PQC | — |
| [Oracle Database@AWS](services/oracle-database-at-aws.md) | Databases | 5 — Does not support PQC | — |
| [Red Hat OpenShift Service on AWS (ROSA)](services/aws-rosa.md) | Compute | 5 — Does not support PQC | — |
| [Amazon Data Lifecycle Manager (DLM)](services/amazon-dlm.md) | Storage | 6 — PQC is not relevant | — |
| [Amazon Detective](services/amazon-detective.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [Amazon DevOps Guru](services/amazon-devops-guru.md) | Management & Governance | 6 — PQC is not relevant | — |
| [Amazon EC2 Image Builder](services/amazon-ec2-image-builder.md) | Compute | 6 — PQC is not relevant | — |
| [Amazon EventBridge Pipes](services/amazon-eventbridge-pipes.md) | Application Integration | 6 — PQC is not relevant | — |
| [Amazon EventBridge Scheduler](services/amazon-eventbridge-scheduler.md) | Application Integration | 6 — PQC is not relevant | — |
| [Amazon GuardDuty](services/amazon-guardduty.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [Amazon Inspector](services/amazon-inspector.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [Amazon Q Developer in chat applications (AWS Chatbot)](services/aws-chatbot.md) | Management & Governance | 6 — PQC is not relevant | — |
| [Amazon Recycle Bin](services/amazon-recycle-bin.md) | Storage | 6 — PQC is not relevant | — |
| [Amazon Route 53 Resolver DNS Firewall](services/amazon-route-53-dns-firewall.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [Amazon Security Lake](services/amazon-security-lake.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [Amazon VPC](services/amazon-vpc.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [Amazon VPC IP Address Manager (IPAM)](services/amazon-vpc-ipam.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS Account Management](services/aws-account-management.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS AppConfig](services/aws-appconfig.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Application Discovery Service](services/aws-application-discovery-service.md) | Migration & Transfer | 6 — PQC is not relevant | — |
| [AWS Artifact](services/aws-artifact.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Audit Manager](services/aws-audit-manager.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Backup](services/aws-backup.md) | Storage | 6 — PQC is not relevant | — |
| [AWS Batch](services/aws-batch.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Billing and Cost Management](services/aws-billing-and-cost-management.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Billing and Cost Management Data Exports](services/aws-bcm-data-exports.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Billing Conductor](services/aws-billing-conductor.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Budgets](services/aws-budgets.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Cloud Development Kit (CDK)](services/aws-cdk.md) | Developer Tools | 6 — PQC is not relevant | — |
| [AWS Cloud WAN](services/aws-cloud-wan.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS CloudShell](services/aws-cloudshell.md) | Developer Tools | 6 — PQC is not relevant | — |
| [AWS Compute Optimizer](services/aws-compute-optimizer.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Control Catalog](services/aws-control-catalog.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Control Tower](services/aws-control-tower.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Cost Explorer](services/aws-cost-explorer.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Distro for OpenTelemetry (ADOT)](services/aws-distro-for-opentelemetry.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Elemental MediaConvert](services/aws-elemental-mediaconvert.md) | Media Services | 6 — PQC is not relevant | — |
| [AWS Fault Injection Service (FIS)](services/aws-fis.md) | Developer Tools | 6 — PQC is not relevant | — |
| [AWS Global Accelerator](services/aws-global-accelerator.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS IAM Access Analyzer](services/aws-iam-access-analyzer.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS IoT Device Defender](services/aws-iot-device-defender.md) | Internet of Things (IoT) | 6 — PQC is not relevant | — |
| [AWS Launch Wizard](services/aws-launch-wizard.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS License Manager](services/aws-license-manager.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Local Zones](services/aws-local-zones.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Managed Services (AMS)](services/aws-managed-services.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Migration Hub](services/aws-migration-hub.md) | Migration & Transfer | 6 — PQC is not relevant | — |
| [AWS Migration Hub Refactor Spaces](services/aws-migration-hub-refactor-spaces.md) | Migration & Transfer | 6 — PQC is not relevant | — |
| [AWS Network Manager](services/aws-network-manager.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS Outposts](services/aws-outposts.md) | Compute | 6 — PQC is not relevant | — |
| [AWS ParallelCluster](services/aws-parallelcluster.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Pricing Calculator](services/aws-pricing-calculator.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS PrivateLink](services/aws-privatelink.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS re:Post Private](services/aws-repost-private.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Resilience Hub](services/aws-resilience-hub.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Resource Access Manager (RAM)](services/aws-ram.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Resource Explorer](services/aws-resource-explorer.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Resource Groups](services/aws-resource-groups.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Savings Plans](services/aws-savings-plans.md) | Cloud Financial Management | 6 — PQC is not relevant | — |
| [AWS Schema Conversion Tool (SCT)](services/aws-sct.md) | Migration & Transfer | 6 — PQC is not relevant | — |
| [AWS Security Hub](services/aws-security-hub.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Serverless Application Model (SAM)](services/aws-sam.md) | Developer Tools | 6 — PQC is not relevant | — |
| [AWS Serverless Application Repository](services/aws-serverless-application-repository.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Service Catalog](services/aws-service-catalog.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Shield](services/aws-shield.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Step Functions](services/aws-step-functions.md) | Application Integration | 6 — PQC is not relevant | — |
| [AWS Support](services/aws-support.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Systems Manager for SAP](services/aws-ssm-for-sap.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS Transform](services/aws-transform.md) | Migration & Transfer | 6 — PQC is not relevant | — |
| [AWS Transit Gateway](services/aws-transit-gateway.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
| [AWS Trusted Advisor](services/aws-trusted-advisor.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS User Notifications](services/aws-user-notifications.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS WAF](services/aws-waf.md) | Security, Identity, & Compliance | 6 — PQC is not relevant | — |
| [AWS Wavelength](services/aws-wavelength.md) | Compute | 6 — PQC is not relevant | — |
| [AWS Well-Architected Tool](services/aws-well-architected-tool.md) | Management & Governance | 6 — PQC is not relevant | — |
| [AWS X-Ray](services/aws-x-ray.md) | Developer Tools | 6 — PQC is not relevant | — |
| [Elastic Load Balancing — Gateway Load Balancer (GWLB)](services/aws-gwlb.md) | Networking & Content Delivery | 6 — PQC is not relevant | — |
