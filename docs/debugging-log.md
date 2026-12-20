# EVABOT Debugging Exercise

## Issue: Unexpected error test returned HTTP 200

### Expected
The API should return HTTP 500 with a safe error response.

### Actual
The test returned HTTP 200 instead of HTTP 500.

### Investigation
The initial test monkeypatched the Python endpoint function.
However, FastAPI had already registered the route handler.

Changing the function reference did not replace the registered
request handler.

### Root Cause
The test modified the wrong reference.

### Resolution
Introduced a dependency injection function for retrieving
the synthetic employee profile.

Used FastAPI dependency_overrides to simulate an unexpected
exception during testing.

### Verification
The test verifies:
- HTTP 500 response.
- Generic error message.
- Internal exception details are not exposed.
- Request ID is included.

### Learning
FastAPI dependency overrides provide a reliable way to
simulate failures and isolate dependencies during testing.
