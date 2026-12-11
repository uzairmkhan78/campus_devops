# Application Documentation

## App1 - Service Application
- Port: 5000
- GET / : Displays service information.
- GET /health : Checks application health.

## App2 - Student Management System
- Port: 5000
- GET / : Displays application information.
- GET /health : Checks application health.
- GET /students : Lists students.
- POST /students : Adds a student.
- GET /students/<student_id> : Gets a student by ID.
- DELETE /students/<student_id> : Deletes a student.
- Storage: In-memory; data resets when the app restarts.

## App3 - Notes Service
- Port: 5000
- GET / : Displays service information.
- GET /health : Checks application health.
- GET /notes : Retrieves notes from MySQL RDS.
- POST /notes : Creates a note in MySQL RDS.
- Environment variables: DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME.
- Returns HTTP 503 when the database is unavailable.

## App4 - IT Helpdesk
- Port: 5000
- GET / : Displays service information.
- GET /health : Checks application health.
- POST /upload : Uploads a file to Amazon S3.
- Environment variable: S3_BUCKET_NAME.
- Returns an error response if the S3 upload fails.
