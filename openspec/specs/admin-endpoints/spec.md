## Purpose

Admin endpoints expose privileged operations for managing users and wordbank data.

## Requirements

### Requirement: POST /admin/approve-user/{user_id} returns stub response
The endpoint SHALL accept a path parameter `user_id` and return `{"message": "Pending to implement: approve user"}` with HTTP 200.

#### Scenario: Stub approve user
- **WHEN** a POST request is sent to `/admin/approve-user/some-uuid`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: approve user"}`

---

### Requirement: POST /admin/wordbank/seed returns stub response
The endpoint SHALL return `{"message": "Pending to implement: seed wordbank"}` with HTTP 200.

#### Scenario: Stub wordbank seed
- **WHEN** a POST request is sent to `/admin/wordbank/seed`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: seed wordbank"}`

---

### Requirement: GET /admin/users returns stub response
The endpoint SHALL return `{"message": "Pending to implement: list pending users"}` with HTTP 200.

#### Scenario: Stub list users
- **WHEN** a GET request is sent to `/admin/users`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: list pending users"}`
