# Sandbox Configuration Guide

This directory contains example configurations for different use cases.

## Configuration File

Claude Code sandbox settings are configured in `.claude/settings.json` in your project root:

```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["example.com"],
    "blockedDomains": ["malicious.com"]
  }
}
```

## Configuration Options

### `enabled` (boolean)
- `true`: Sandbox is active, network requests are filtered
- `false`: Sandbox is disabled, all network access allowed
- **Default**: `true` (recommended)

### `allowedDomains` (array of strings)
List of domains that are permitted for network access.

**Examples**:
```json
"allowedDomains": [
  "example.com",           // Exact domain
  "*.example.com",         // All subdomains
  "api.service.com",       // Specific subdomain
  "localhost",             // Local development
  "127.0.0.1"              // Loopback address
]
```

**Wildcard Rules**:
- `*.example.com` matches `api.example.com`, `cdn.example.com`, etc.
- Does NOT match `example.com` itself (add it separately if needed)
- `*` alone is not supported (use `enabled: false` instead)

### `blockedDomains` (array of strings)
List of domains to explicitly block, even if they would match `allowedDomains`.

**Use Cases**:
- Block specific subdomains: Allow `*.company.com` but block `production.company.com`
- Block analytics: Block `analytics.google.com` while allowing other Google services
- Override wildcards: Fine-tune broad allowlist entries

**Priority**: `blockedDomains` takes precedence over `allowedDomains`

## Example Configurations

See `example-configs.json` for complete configurations including:

1. **Minimal Security** - Maximum isolation
2. **Package Development** - Python, Node.js, Ruby
3. **API Development** - Third-party API testing
4. **Web Development** - Full-stack development
5. **Data Science** - ML and data workflows
6. **Enterprise** - Corporate environments
7. **Testing** - Safe test execution
8. **Education** - Teaching and learning
9. **Code Review** - PR review safety

## Configuration Best Practices

### 1. Start Minimal
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["localhost"]
  }
}
```
Add domains only as needed.

### 2. Document Your Choices
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "api.github.com",        // Required for GitHub integration
      "pypi.org",              // Python package installation
      "*.internal.company.com" // Internal APIs
    ]
  }
}
```

### 3. Use Specific Domains Over Wildcards
```json
// Good
"allowedDomains": ["api.stripe.com", "files.stripe.com"]

// Less secure
"allowedDomains": ["*.stripe.com"]
```

### 4. Layer Security
Don't rely on sandboxing alone:
- Code review
- Dependency scanning (`pip-audit`, `npm audit`)
- Regular updates
- Principle of least privilege

### 5. Environment-Specific Configs

**Development** (`.claude/settings.json`):
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["localhost", "*.test", "api.github.com"]
  }
}
```

**CI/CD** (stricter):
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["pypi.org", "files.pythonhosted.org"],
    "blockedDomains": ["*"]
  }
}
```

## Common Patterns

### Allow Package Managers
```json
"allowedDomains": [
  "pypi.org",                    // Python
  "files.pythonhosted.org",      // Python
  "registry.npmjs.org",          // Node.js
  "rubygems.org",                // Ruby
  "repo.maven.apache.org",       // Java/Maven
  "crates.io"                    // Rust
]
```

### Block Analytics in Development
```json
"blockedDomains": [
  "analytics.google.com",
  "*.amplitude.com",
  "*.segment.io",
  "*.mixpanel.com"
]
```

### Allow Local Development
```json
"allowedDomains": [
  "localhost",
  "127.0.0.1",
  "*.local",
  "*.localhost"
]
```

### Allow Common CDNs
```json
"allowedDomains": [
  "cdn.jsdelivr.net",
  "unpkg.com",
  "cdnjs.cloudflare.com",
  "fonts.googleapis.com",
  "fonts.gstatic.com"
]
```

## Troubleshooting

### Issue: Legitimate request blocked

**Solution**: Check the error message for the blocked domain and add it to `allowedDomains`:

```json
"allowedDomains": ["api.example.com"]
```

### Issue: Too permissive, want to block specific subdomain

**Solution**: Use `blockedDomains` to override:

```json
"allowedDomains": ["*.example.com"],
"blockedDomains": ["unsafe.example.com"]
```

### Issue: Need to temporarily disable sandbox

**Solution**: Set `enabled: false`, but re-enable as soon as possible:

```json
{
  "sandbox": {
    "enabled": false  // ⚠️ Remember to re-enable!
  }
}
```

### Issue: Wildcard not working as expected

**Common mistake**: `*.example.com` does NOT match `example.com`

**Solution**: Add both:
```json
"allowedDomains": ["example.com", "*.example.com"]
```

## Testing Your Configuration

Use the provided demo scripts to test your configuration:

```bash
# Test network restrictions
python demos/1-network-restrictions/demo.py

# Test security protections
python demos/2-security-examples/security_demo.py
```

## Security Considerations

### What Sandboxing Protects Against:
- ✓ Unauthorized data exfiltration
- ✓ Malicious callback to C2 servers
- ✓ Credential harvesting
- ✓ Supply chain attack payloads
- ✓ Accidental production API calls

### What Sandboxing Does NOT Protect Against:
- ✗ File system access (use OS-level permissions)
- ✗ Local process exploitation
- ✗ Allowed domain compromises
- ✗ Application-level vulnerabilities

### Defense in Depth

Combine sandboxing with:
1. **Code review**: Manual inspection of code changes
2. **Dependency scanning**: `pip-audit`, `npm audit`, Snyk
3. **Access control**: Limit file and system permissions
4. **Monitoring**: Log and alert on suspicious behavior
5. **Updates**: Keep dependencies current

## Additional Resources

- [Claude Code Documentation](https://docs.claude.com/en/docs/claude-code)
- [Sandbox Settings Reference](https://docs.claude.com/en/docs/claude-code/settings#sandbox-settings)
- [Engineering Blog Post](https://www.anthropic.com/engineering/claude-code-sandboxing)

## Quick Reference

| Configuration | Security Level | Network Access | Best For |
|--------------|----------------|----------------|----------|
| Minimal | Highest | Localhost only | Untrusted code |
| Package Dev | High | Package registries | Installing dependencies |
| API Dev | Medium | Select APIs | API integration |
| Web Dev | Medium | CDNs, APIs, packages | Full-stack work |
| Disabled | None | Unrestricted | Trusted code only |

Choose the configuration that matches your security requirements and workflow needs.
