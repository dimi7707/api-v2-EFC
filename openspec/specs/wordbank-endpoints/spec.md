## Purpose

Wordbank endpoints provide access to the vocabulary word list and individual word details.

## Requirements

### Requirement: GET /wordbank returns stub response
The endpoint SHALL return `{"message": "Pending to implement: get wordbank"}` with HTTP 200.

#### Scenario: Stub wordbank list
- **WHEN** a GET request is sent to `/wordbank`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: get wordbank"}`

---

### Requirement: GET /wordbank/{id} returns stub response
The endpoint SHALL accept a path parameter `id` and return `{"message": "Pending to implement: get word detail"}` with HTTP 200.

#### Scenario: Stub word detail
- **WHEN** a GET request is sent to `/wordbank/some-uuid`
- **THEN** the response is HTTP 200 with `{"message": "Pending to implement: get word detail"}`
