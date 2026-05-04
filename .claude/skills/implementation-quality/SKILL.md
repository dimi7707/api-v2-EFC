---
name: implementation-quality
description: Review and improve solution implementations across any programming language using language-agnostic principles. Use this skill whenever the user is implementing a feature, writing code, refactoring, or asking for guidance on code quality. Covers function design (Single Responsibility Principle, readability), eliminating hardcoding (constants, parameterization), avoiding code duplication (DRY), performance optimization, error handling, security, documentation, and test coverage. Apply this skill to catch quality issues early, ensure maintainability, and guide implementation decisions before code is deployed.
---

# Implementation Quality

A comprehensive guide for reviewing and improving code implementations across any programming language. This skill helps you design solutions that are maintainable, performant, secure, and well-tested.

## When to Use This Skill

Apply this skill when:
- **Writing new features or functions** - Ensure design quality from the start
- **Refactoring existing code** - Identify improvement opportunities
- **Code review scenarios** - Evaluate quality against established principles
- **Troubleshooting performance issues** - Profile and optimize bottlenecks
- **Security audits** - Identify validation, injection, or data exposure risks
- **Test planning** - Determine what and how to test

## Core Principles

### 1. Function Design & Single Responsibility Principle (SRP)

**Goal**: Each function should do one thing and do it well.

**Checklist**:
- ✅ Function name clearly describes what it does
- ✅ Function is short enough to understand at a glance (< 20-30 lines as a guideline)
- ✅ Function takes minimal parameters (< 3-4 ideally; use objects/records for multiple related params)
- ✅ Function has a single reason to change
- ✅ Complex logic is extracted into helper functions
- ✅ Function doesn't mix concerns (e.g., data fetching + business logic + formatting)

**Red Flags**:
- Functions with names like `process()`, `handle()`, `do()` (too vague)
- Functions doing multiple unrelated things (API calls + data transformation + logging)
- God functions or long chains of if/else
- Deeply nested logic (more than 3 levels)

**Example Pattern**:
```
❌ BAD: function generateReport(data, filters, format) { 
  // 50+ lines: validate input, query DB, transform data, 
  // apply filters, format output, handle errors
}

✅ GOOD: 
  - function validateReportInput(data)
  - function fetchReportData(filters)
  - function transformData(raw)
  - function formatOutput(data, format)
  - function generateReport(data, filters, format) { calls above }
```

---

### 2. Eliminate Hardcoding: Constants & Parameterization

**Goal**: All "magic strings," "magic numbers," and configuration values should come from a single source of truth.

**Checklist**:
- ✅ No hardcoded strings scattered in code (e.g., `"production"`, `"/api/users"`, `"YYYY-MM-DD"`)
- ✅ No magic numbers (e.g., `3600` for seconds, `255` for color, timeouts)
- ✅ All configuration lives in one place: env vars, config files, or constants module
- ✅ Environment-specific values (API URLs, timeouts, feature flags) are parameterized
- ✅ Business constants (max retries, rate limits, thresholds) are named and centralized
- ✅ Format strings (date patterns, regex patterns) are constants, not embedded

**Red Flags**:
- Same string/number appears in multiple places
- Hardcoded paths (file systems, API endpoints)
- Credentials or secrets in code
- Magic timing values (delays, timeouts) sprinkled throughout

**Example Pattern**:
```
❌ BAD:
  const data = await fetch(`https://api.example.com/users/${id}`);
  setTimeout(() => retry(), 5000);
  if (items.length > 100) { /* pagination */ }

✅ GOOD:
  const API_BASE_URL = process.env.API_BASE_URL;
  const API_USERS_ENDPOINT = `${API_BASE_URL}/users`;
  const RETRY_DELAY_MS = 5000;
  const MAX_ITEMS_PER_PAGE = 100;
  
  const data = await fetch(`${API_USERS_ENDPOINT}/${id}`);
  setTimeout(() => retry(), RETRY_DELAY_MS);
  if (items.length > MAX_ITEMS_PER_PAGE) { /* pagination */ }
```

**Where to store constants**:
- **Language-agnostic**: Separate `constants.ts`, `config.py`, `.env` files
- **Grouped by domain**: `api.constants`, `database.constants`, `ui.constants`
- **Exported cleanly**: Use modules/namespaces to avoid global pollution

---

### 3. DRY: Don't Repeat Yourself

**Goal**: If you write the same logic twice, extract it into a reusable function.

**Checklist**:
- ✅ Repeated code patterns are extracted to functions
- ✅ Similar logic across different parts is unified
- ✅ Utility/helper functions are leveraged, not reimplemented
- ✅ Loops and iterations use library functions (map, filter, reduce) to avoid boilerplate
- ✅ Conditional logic is abstracted when similar patterns repeat
- ✅ No copy-paste code; instead, parameterize differences

**Red Flags**:
- Same conditional block appears 3+ times
- Identical loops with minor variable name changes
- Duplicated validation logic
- Copy-paste comments alongside duplicate code

**Example Pattern**:
```
❌ BAD:
  // In UserService
  if (user.role !== 'admin' && user.role !== 'moderator') return null;
  
  // In PostService
  if (post.role !== 'admin' && post.role !== 'moderator') return null;
  
  // In CommentService
  if (comment.role !== 'admin' && comment.role !== 'moderator') return null;

✅ GOOD:
  // In permissions.ts
  const PRIVILEGED_ROLES = ['admin', 'moderator'];
  function isPrivileged(entity) {
    return PRIVILEGED_ROLES.includes(entity.role);
  }
  
  // Usage
  if (!isPrivileged(user)) return null;
  if (!isPrivileged(post)) return null;
  if (!isPrivileged(comment)) return null;
```

---

### 4. Documentation & Code Clarity

**Goal**: Code should be clear enough to understand without extensive comments, but complex logic should be documented.

**Checklist**:
- ✅ Function names are descriptive and self-documenting
- ✅ Complex algorithms or business logic have explanatory comments
- ✅ Public functions/APIs have docstrings (JSDoc, docstrings, comments)
- ✅ Why decisions (not what) are documented when non-obvious
- ✅ Edge cases and assumptions are noted
- ✅ No outdated or misleading comments
- ✅ Type hints/annotations are present (TypeScript, Python type hints)

**Red Flags**:
- Code that requires extensive comments to understand
- Outdated comments that contradict the code
- Single-letter variable names in complex logic
- No docstrings on public APIs
- Comments stating the obvious (`i++; // increment i`)

**Documentation Template**:
```
/**
 * Fetches user data and applies filters, returning paginated results.
 * 
 * @param {string} userId - The user ID to fetch
 * @param {Object} filters - Filter criteria (optional)
 * @param {number} filters.limit - Max results per page (default: 10)
 * @param {number} filters.offset - Results to skip (default: 0)
 * @returns {Promise<{data: User[], total: number}>}
 * @throws {NotFoundError} If user doesn't exist
 * @throws {ValidationError} If filters are invalid
 * 
 * @example
 * const result = await fetchUserData('user123', { limit: 20 });
 */
function fetchUserData(userId, filters = {}) { ... }
```

---

### 5. Error Handling & Logging

**Goal**: Anticipate failures and handle them gracefully with meaningful messages.

**Checklist**:
- ✅ Try-catch blocks wrap risky operations (network, file I/O, parsing)
- ✅ Errors are caught at the right level (not swallowed silently)
- ✅ Error messages are descriptive (context, what failed, how to recover)
- ✅ Errors are logged with appropriate severity levels (error, warn, info, debug)
- ✅ User-facing errors are distinct from internal errors
- ✅ Retry logic is implemented for transient failures (with exponential backoff)
- ✅ Circuit breakers prevent cascading failures
- ✅ Finally blocks clean up resources (close connections, cancel timers)

**Red Flags**:
- `catch (e) {}` with no handling (silent failures)
- Generic error messages (`"Error occurred"` vs `"Failed to fetch user from /api/users: timeout after 5s"`)
- Logging every variable without context
- No distinction between retryable and permanent failures
- Resource leaks (unclosed connections, lingering timers)

**Error Handling Pattern**:
```
❌ BAD:
  try {
    const data = await fetchAPI();
  } catch (e) {
    console.log('error');
  }

✅ GOOD:
  try {
    const data = await fetchAPI();
  } catch (error) {
    if (error.code === 'ECONNREFUSED') {
      logger.warn(`API unreachable at ${API_URL}, retrying...`);
      return retryWithBackoff();
    } else if (error.code === 'ENOTFOUND') {
      logger.error(`Invalid API endpoint: ${API_URL}`, { error });
      throw new ConfigError(`API_URL misconfigured: ${API_URL}`);
    } else {
      logger.error(`Unexpected API error: ${error.message}`, { statusCode: error.statusCode, error });
      throw error;
    }
  }
```

---

### 6. Security & Input Validation

**Goal**: Validate all inputs and protect against common vulnerabilities.

**Checklist**:
- ✅ All external inputs are validated (query params, request bodies, file uploads)
- ✅ Type checking happens early (wrong type = reject immediately)
- ✅ Length/size limits are enforced (prevent DoS, buffer overflows)
- ✅ SQL/command injection is prevented (parameterized queries, escape properly)
- ✅ XSS protection (sanitize HTML, escape user input in templates)
- ✅ CSRF tokens used for state-changing operations
- ✅ Authentication & authorization checks before sensitive operations
- ✅ Secrets (API keys, credentials) never logged or exposed
- ✅ Rate limiting on public endpoints
- ✅ Sensitive data is encrypted at rest and in transit

**Red Flags**:
- No input validation on user-supplied data
- Direct string interpolation in queries (`"SELECT * FROM users WHERE id = " + id`)
- User data rendered directly in HTML without escaping
- Credentials hardcoded or logged
- No authentication before delete/modify operations
- File upload without type/size validation

**Validation Pattern**:
```
❌ BAD:
  app.post('/users', (req, res) => {
    const user = req.body;  // No validation!
    db.query(`INSERT INTO users VALUES (${user.name}, ${user.email})`);
    res.send('User created');
  });

✅ GOOD:
  const userSchema = {
    name: { type: 'string', minLength: 1, maxLength: 100 },
    email: { type: 'string', pattern: EMAIL_REGEX },
  };
  
  app.post('/users', authenticate, authorize('admin'), (req, res) => {
    const validation = validateSchema(req.body, userSchema);
    if (!validation.valid) {
      return res.status(400).json({ errors: validation.errors });
    }
    
    // Use parameterized queries
    const query = 'INSERT INTO users (name, email) VALUES (?, ?)';
    db.query(query, [req.body.name, req.body.email], (err, result) => {
      if (err) return handleError(err);
      res.json({ id: result.insertId });
    });
  });
```

---

### 7. Performance & Optimization

**Goal**: Identify and eliminate bottlenecks; write efficient code.

**Checklist**:
- ✅ Database queries are optimized (no N+1 problems, proper indexing)
- ✅ Unnecessary computations are removed (caching, memoization)
- ✅ Large operations are paginated or streamed
- ✅ Async operations don't block (use async/await, promises correctly)
- ✅ Bundle sizes and dependencies are reasonable
- ✅ Loops don't do unnecessary work in each iteration
- ✅ Recursion depth is bounded (prevent stack overflow)
- ✅ Memory leaks are avoided (listeners removed, timers cleared, references released)

**Red Flags**:
- Queries inside loops (N+1)
- Recalculating values in tight loops
- Synchronous I/O (file reads, network calls blocking main thread)
- Unbounded recursion or loops
- Event listeners that aren't cleaned up
- Large objects copied unnecessarily

**Performance Pattern**:
```
❌ BAD:
  function getUsers(ids) {
    return ids.map(id => db.query(`SELECT * FROM users WHERE id = ?`, id));
    // N queries for N users!
  }

✅ GOOD:
  function getUsers(ids) {
    return db.query(`SELECT * FROM users WHERE id IN (?)`, [ids]);
    // Single query, uses index on id
  }
  
  // With caching:
  const cache = new Map();
  function getUserCached(id) {
    if (cache.has(id)) return cache.get(id);
    const user = db.query(`SELECT * FROM users WHERE id = ?`, id);
    cache.set(id, user);
    return user;
  }
```

---

### 8. Testing Strategy

**Goal**: Test coverage should match risk and complexity.

**Checklist**:
- ✅ New functions have unit tests (critical business logic, edge cases)
- ✅ Integration points (APIs, DB, external services) have integration tests
- ✅ Edge cases and error conditions are tested
- ✅ Tests are readable and maintainable (good names, setup clarity)
- ✅ Mock/stub external dependencies appropriately
- ✅ Tests don't rely on execution order (independent)
- ✅ Performance-critical paths have performance tests
- ✅ Security-sensitive code has security test cases

**Questions to Ask**:
- What are the critical paths in this feature?
- What edge cases could break this?
- What external dependencies need mocking?
- What error scenarios should we test?

**Testing Pattern**:
```
❌ BAD:
  // No tests at all
  function addTax(price) {
    return price * 1.1;
  }

✅ GOOD:
  describe('addTax', () => {
    test('should add 10% tax to price', () => {
      expect(addTax(100)).toBe(110);
    });
    
    test('should handle zero price', () => {
      expect(addTax(0)).toBe(0);
    });
    
    test('should handle negative price (error case)', () => {
      expect(() => addTax(-10)).toThrow('Price cannot be negative');
    });
    
    test('should handle floating point precision', () => {
      expect(addTax(19.99)).toBeCloseTo(21.989, 2);
    });
  });
```

---

## Implementation Quality Checklist (Quick Reference)

Use this checklist when reviewing any implementation:

- [ ] **Function Design**: SRP, short, clear names, minimal params
- [ ] **Hardcoding**: All magic strings/numbers are constants or parameterized
- [ ] **DRY**: No repeated logic; extracted to reusable functions
- [ ] **Documentation**: Clear names, docstrings on public APIs, complex logic explained
- [ ] **Error Handling**: Try-catch, meaningful messages, appropriate logging levels
- [ ] **Security**: Input validation, injection prevention, no exposed secrets
- [ ] **Performance**: No N+1, unnecessary recursion, or memory leaks
- [ ] **Testing**: Critical paths tested, edge cases covered, mocks in place

---

## Common Pitfalls & How to Avoid Them

| Pitfall | Why It Happens | How to Fix |
|---------|----------------|-----------|
| **Mixed concerns** | Trying to do too much in one function | Break into smaller, focused functions |
| **Hardcoded values** | Quick fixes that become permanent | Define constants from day one |
| **Copy-paste code** | Faster to duplicate than refactor | Always extract repetition |
| **Silent failures** | Catching exceptions without handling | Log/throw with context |
| **No input validation** | Assumes inputs are always correct | Validate early, fail fast |
| **N+1 queries** | Looping and querying per item | Batch queries or use joins |
| **Untested code** | "I'll test it later" → never happens | Write tests as you code |
| **Unclear variable names** | `x`, `temp`, `data` | Use descriptive, domain-aware names |

---

## Next Steps

1. **Review your implementation** against each principle above
2. **Identify gaps** (which principles are missing?)
3. **Refactor prioritized issues** (start with SRP and DRY)
4. **Add tests** for critical logic
5. **Document** public APIs and complex decisions
6. **Performance test** if dealing with scale
7. **Security audit** if handling user data or external input

Remember: **Good code is not written; it's refined.** Use this skill iteratively as you develop.