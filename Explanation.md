# Explanation of the Bug and Fix

## What was the bug?
1. **Token Refresh Logic:** The client skipped refreshing tokens stored as dictionaries. If `oauth2_token` was a dict, it bypassed the refresh but failed the header-setting check.
2. **Mutable Headers:** The `request` method mutated the input `headers` dictionary, causing auth token leakage into subsequent requests.
3. **Unsafe URL Construction:** String concatenation of the base URL and path (`f"...{path}"`) was unsafe. Paths without a leading slash resulted in invalid URLs.
4. **Missing Test Coverage:** The codebase had no tests for the expiration logic. If `OAuth2Token.expired` was broken, it would go undetected.
5. **Logging Best Practices:** Migrated the entire codebase from `print` statements to a professional `logging` system for better observability and production readiness.

## Why did it happen?
1. The condition `if not self.oauth2_token or ...` was truthy for dictionaries, bypassing the refresh.
2. The code modified the input `headers` dictionary directly instead of working on a copy.
3. The logic assumed all `path` inputs would start with a `/`.
4. The initial test suite only covered the "valid token" and "missing token" paths.
5. Standard `print()` statements are difficult to manage in production; `logging` allows for different levels (INFO/DEBUG) and persistence.

## Why does your fix actually solve it?
1. The new condition ensures any non-`OAuth2Token` state forces a refresh.
2. Using `headers.copy()` protects original input from mutation.
3. Added logic to ensure paths are always prefixed with a slash.
4. Added `test_api_request_refreshes_when_token_is_expired` to verify the fix for expired tokens.
5. Implemented `logging.getLogger(__name__)` to provide clean, leveled output for tracing logic and debugging.

## What’s one realistic case / edge case your tests still don’t cover?
**Thread Safety**: Multiple threads making simultaneous requests could trigger concurrent token refreshes, leading to race conditions without a locking mechanism.
