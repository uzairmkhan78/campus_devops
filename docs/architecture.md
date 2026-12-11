# Cloud Deployment Project Architecture

## Overview
The project contains four containerized applications deployed using AWS ECS.

## AWS Components
- Amazon ECS/Fargate: Runs application containers.
- Application Load Balancer (ALB): Routes incoming requests.
- Amazon RDS MySQL: Stores App3 notes.
- AWS Secrets Manager: Securely stores database credentials.
- Amazon S3: Stores files uploaded by App4.
- IAM: Controls access to AWS resources.

## Applications
- App1: Service application.
- App2: Student Management System.
- App3: Notes Service connected to RDS.
- App4: IT Helpdesk connected to S3.

## Security
Database credentials are stored in AWS Secrets Manager.
App4 uses restricted S3 upload permissions.
AWS access should follow least-privilege principles.
