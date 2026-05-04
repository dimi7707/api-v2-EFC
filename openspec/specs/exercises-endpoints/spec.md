## Purpose

Exercises endpoints handle generation and delivery of learning exercises to users.

## Requirements

### Requirement: POST /exercises/generate returns stub response
The endpoint SHALL return `{"message": "Pending to implement: generate exercise"}` with HTTP 200.

#### Scenario: Stub exercise generation
- **WHEN** a POST request is sent to `/exercises/generate` with any JSON body
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: generate exercise"}`
