# Ports and URLs

## Application Ports
All four applications listen on container port 5000.

## Local Testing Ports
- App1: http://localhost:5101
- App2: http://localhost:5102
- App3: http://localhost:5103
- App4: http://localhost:5104

## Health Check URLs
- App1: http://localhost:5101/health
- App2: http://localhost:5102/health
- App3: http://localhost:5103/health
- App4: http://localhost:5104/health

## AWS Deployment
The applications are accessed through the Application Load Balancer.
Add the verified ALB DNS name and routing paths here after confirming them.
