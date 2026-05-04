## Purpose

Session endpoints manage learning session lifecycle — retrieving the next session, starting sessions, submitting activity, and fetching results.

## Requirements

### Requirement: GET /sessions/next returns stub response
The endpoint SHALL return `{"message": "Pending to implement: get next session"}` with HTTP 200.

#### Scenario: Stub next session
- **WHEN** a GET request is sent to `/sessions/next`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: get next session"}`

---

### Requirement: POST /sessions returns stub response
The endpoint SHALL return `{"message": "Pending to implement: start session"}` with HTTP 200.

#### Scenario: Stub start session
- **WHEN** a POST request is sent to `/sessions`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: start session"}`

---

### Requirement: POST /sessions/{id}/activity returns stub response
The endpoint SHALL accept a path parameter `id` and return `{"message": "Pending to implement: submit activity"}` with HTTP 200.

#### Scenario: Stub submit activity
- **WHEN** a POST request is sent to `/sessions/123/activity`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: submit activity"}`

---

### Requirement: GET /sessions/{id}/results returns stub response
The endpoint SHALL accept a path parameter `id` and return `{"message": "Pending to implement: session results"}` with HTTP 200.

#### Scenario: Stub session results
- **WHEN** a GET request is sent to `/sessions/123/results`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: session results"}`
