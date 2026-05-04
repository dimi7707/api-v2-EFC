## Purpose

User progress endpoints expose a user's learning progress dashboard, statistics, and cohort membership.

## Requirements

### Requirement: GET /user/progress returns stub response
The endpoint SHALL return `{"message": "Pending to implement: user progress dashboard"}` with HTTP 200.

#### Scenario: Stub user progress
- **WHEN** a GET request is sent to `/user/progress`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: user progress dashboard"}`

---

### Requirement: GET /user/stats returns stub response
The endpoint SHALL return `{"message": "Pending to implement: user stats"}` with HTTP 200.

#### Scenario: Stub user stats
- **WHEN** a GET request is sent to `/user/stats`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: user stats"}`

---

### Requirement: GET /user/cohorts returns stub response
The endpoint SHALL return `{"message": "Pending to implement: user cohorts"}` with HTTP 200.

#### Scenario: Stub user cohorts
- **WHEN** a GET request is sent to `/user/cohorts`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: user cohorts"}`
