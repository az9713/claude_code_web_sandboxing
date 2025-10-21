# Network Restrictions Demo

This demo shows how Claude Code Web Sandboxing controls network access.

## What It Demonstrates

- **Default-deny policy**: All network requests are blocked by default
- **Allowlist mechanism**: Only explicitly permitted domains are accessible
- **Protection against data exfiltration**: Prevents unauthorized data transmission
- **Local network isolation**: Controls access to localhost and local services

## Running the Demo

```bash
python demo.py
```

## Expected Behavior

In a sandboxed environment:

1. **Blocked requests**: Most external URLs will be blocked
2. **Allowed requests**: Only whitelisted domains (e.g., pypi.org, api.github.com) will succeed
3. **Error messages**: Clear indication of why requests failed

## Understanding the Output

- ✓ SUCCESS: The domain is in the allowlist
- ✗ BLOCKED: The sandbox prevented the request
- ✗ TIMEOUT: Network request timed out (may indicate blocking)

## Security Benefits

This prevents:
- Malicious code from sending data to external servers
- Credential theft via unauthorized API calls
- Callback to command-and-control servers
- Data leakage through third-party services
