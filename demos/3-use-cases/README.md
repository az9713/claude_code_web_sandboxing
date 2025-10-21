# Use Cases for Web Sandboxing

This directory contains real-world use case demonstrations for Claude Code Web Sandboxing.

## Available Demos

### 1. Secure Package Management (`package_manager.py`)

Shows how to safely install packages from PyPI, npm, etc. while preventing malicious post-install scripts from:
- Exfiltrating environment variables
- Downloading additional malware
- Calling back to attacker servers

**Run**: `python package_manager.py`

**Key Benefits**:
- Allow legitimate package registries
- Block malicious post-install behavior
- Prevent supply chain attacks

### 2. API Development (`api_development.py`)

Demonstrates controlled API access during development and testing:
- Prevent test data from reaching production analytics
- Safely test third-party API integrations
- Block accidental production API calls

**Run**: `python api_development.py`

**Key Benefits**:
- Controlled testing environment
- Prevent data leaks
- Safe third-party integration

## When to Use Web Sandboxing

### Perfect For:

1. **Installing untrusted packages**
   - Open source dependencies
   - Community contributions
   - Packages from unknown maintainers

2. **Testing integrations**
   - Third-party APIs
   - External services
   - Webhook endpoints

3. **Development environments**
   - Prevent production access
   - Isolate test data
   - Safe experimentation

4. **Code review**
   - Run PR code safely
   - Test contributions
   - Verify behavior

5. **Education and training**
   - Safe learning environment
   - Experiment without risk
   - Demonstrate security concepts

### Not Suitable For:

- Production deployments (use proper cloud security)
- Already trusted, vetted code
- Simple scripts with no network access

## Common Configuration Patterns

### Minimal (Most Secure)
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["localhost"]
  }
}
```

### Package Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "pypi.org",
      "files.pythonhosted.org",
      "registry.npmjs.org"
    ]
  }
}
```

### API Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "api.github.com",
      "api.stripe.com",
      "*.test-environment.com"
    ],
    "blockedDomains": [
      "*.production-domain.com"
    ]
  }
}
```

### Full Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "127.0.0.1",
      "*.local",
      "api.github.com",
      "pypi.org",
      "files.pythonhosted.org",
      "registry.npmjs.org",
      "cdn.jsdelivr.net"
    ]
  }
}
```

## Tips for Effective Sandboxing

1. **Start restrictive**: Begin with minimal allowlist, add as needed
2. **Document decisions**: Comment why each domain is allowed
3. **Review regularly**: Periodically audit your allowlist
4. **Use wildcards carefully**: `*.example.com` allows all subdomains
5. **Monitor blocked requests**: Check logs to understand behavior
6. **Layer security**: Combine with other security practices

## Real-World Impact

Web sandboxing would have prevented:

- **event-stream (2018)**: NPM package hijacked for Bitcoin theft
- **ctx, phpass (2022)**: PyPI packages stealing AWS credentials
- **ua-parser-js (2021)**: Popular package infected with malware
- **Codecov (2021)**: Bash uploader script modified to exfiltrate secrets

## Learn More

See the individual demo scripts for detailed examples and explanations.
