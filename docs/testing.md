# Testing Documentation

## Local Application Tests
- App1 health check: HTTP 200 - Passed
- App2 health check: HTTP 200 - Passed
- App3 health check: HTTP 200 - Passed
- App4 health check: HTTP 200 - Passed
- App2 student operations: Passed
- App4 S3 upload: HTTP 201 - Passed
- Container restart checks: Passed

## Database Availability
App3 could not connect to RDS during local testing.
It returned HTTP 503 instead of crashing.

## Application Storage
- App2 uses in-memory storage.
- App3 uses MySQL RDS.
- App4 uses Amazon S3.

## AWS Deployment
The team reported successful ECS deployment of App3 and App4.
App3 note creation and retrieval still need verification on ECS.
### Restart Verification

All four application containers were restarted successfully.
After restarting, all four health endpoints returned HTTP 200 OK.

- App1: PASS
- App2: PASS
- App3: PASS
- App4: PASS
