# Application Demo Flow

## Request Flow
1. A user sends a request to the Application Load Balancer (ALB).
2. The ALB routes the request to the correct application.
3. Amazon ECS/Fargate runs the application containers.
4. App1 displays service information.
5. App2 manages student records.
6. App3 stores and retrieves notes using MySQL RDS.
7. App4 uploads helpdesk files to Amazon S3.

## Supporting AWS Services
- RDS stores App3 notes.
- S3 stores App4 uploaded files.
- Secrets Manager securely stores database credentials.
- IAM manages permissions.

## Demo Checks
- Open each application's home page.
- Check each application's /health endpoint.
- Test App2 student operations.
- Test App3 note operations when RDS is available.
- Test App4 file upload when S3 is available.
