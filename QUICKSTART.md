# Quick Start Guide

Get up and running with Claude Code Web Sandboxing in 5 minutes!

## What You'll Learn

1. How to enable web sandboxing
2. How to run the demos
3. How to configure for your use case
4. How to verify it's working

## Step 1: Understand Web Sandboxing (1 minute)

Web sandboxing controls which domains your code can access over the network. It:

- **Blocks** unauthorized network requests by default
- **Allows** only explicitly whitelisted domains
- **Protects** against data exfiltration and malicious callbacks

Think of it as a firewall for your code execution environment.

## Step 2: Run Your First Demo (2 minutes)

Let's see sandboxing in action:

```bash
# Run the network restrictions demo
python demos/1-network-restrictions/demo.py
```

**What to expect**: You'll see various network requests being attempted. Most will be blocked (✗), showing the sandbox is working!

## Step 3: Try the Security Demo (1 minute)

See how sandboxing protects against real threats:

```bash
# Run the security examples
python demos/2-security-examples/security_demo.py
```

**What to expect**: Simulated attacks (data exfiltration, credential harvesting, etc.) will be blocked by the sandbox.

## Step 4: Configure for Your Needs (1 minute)

Create a configuration file at `.claude/settings.json`:

### For Python Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "pypi.org",
      "files.pythonhosted.org"
    ]
  }
}
```

### For Node.js Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "registry.npmjs.org",
      "cdn.jsdelivr.net"
    ]
  }
}
```

### For API Development
```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "api.github.com",
      "api.stripe.com"
    ]
  }
}
```

See `demos/4-configuration/example-configs.json` for more examples!

## Step 5: Verify It's Working (30 seconds)

Run a quick test:

```bash
# This should succeed (allowed)
python examples/safe-requests.py

# This should be blocked (malicious)
python examples/blocked-requests.py
```

If you see ✓ BLOCKED messages, sandboxing is working correctly!

## Common Use Cases

### Installing Packages Safely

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

Now `pip install` and `npm install` work, but malicious post-install scripts can't exfiltrate data!

### Testing APIs

```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "localhost",
      "api.github.com"
    ],
    "blockedDomains": [
      "analytics.google.com",
      "*.production-domain.com"
    ]
  }
}
```

Test your API integrations without hitting production or sending analytics!

### Code Review

```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": ["localhost"]
  }
}
```

Run pull request code safely - even malicious PRs can't exfiltrate data!

## Troubleshooting

### "My legitimate request is being blocked"

**Solution**: Add the domain to `allowedDomains`

```json
{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "the-domain-you-need.com"
    ]
  }
}
```

### "How do I know what domain to allow?"

**Solution**: Check the error message - it will tell you which domain was blocked.

### "I need to disable sandboxing temporarily"

**Solution**: Set `enabled: false` (but re-enable it ASAP!)

```json
{
  "sandbox": {
    "enabled": false
  }
}
```

### "Wildcard not matching what I expected"

**Common mistake**: `*.example.com` does NOT match `example.com` itself.

**Solution**: Add both:
```json
"allowedDomains": ["example.com", "*.example.com"]
```

## Next Steps

- **Explore demos**: Run all demos in `demos/` to see different scenarios
- **Read real-world examples**: Check `examples/real-world-scenarios.py` for actual incidents
- **Customize configuration**: See `demos/4-configuration/README.md` for detailed options
- **Read the docs**: Visit https://docs.claude.com/en/docs/claude-code/settings#sandbox-settings

## Quick Reference

| Want to... | Configuration |
|-----------|---------------|
| Block everything | `"allowedDomains": ["localhost"]` |
| Allow package installs | Add `pypi.org`, `registry.npmjs.org` |
| Allow specific API | Add `api.service.com` |
| Block analytics | Add to `blockedDomains` |
| Disable sandbox | `"enabled": false` ⚠️ |

## Best Practices

1. ✅ **Start minimal**: Only allow what you need
2. ✅ **Document why**: Comment why each domain is allowed
3. ✅ **Review regularly**: Audit your allowlist monthly
4. ✅ **Test changes**: Run demos after config changes
5. ✅ **Layer security**: Use with code review and scanning

## Security Reminder

Web sandboxing is one layer of security. Also use:

- 🔍 Code review for all changes
- 📦 Dependency scanning (`pip-audit`, `npm audit`)
- 🔒 Principle of least privilege
- 📋 Regular security updates
- 📊 Monitoring and logging

## Getting Help

- 📚 Full documentation: `README.md`
- ⚙️ Configuration guide: `demos/4-configuration/README.md`
- 🔒 Security examples: `demos/2-security-examples/`
- 🌐 Online docs: https://docs.claude.com/en/docs/claude-code

---

**You're all set!** 🎉

Web sandboxing is now protecting your development environment. Happy (and safe) coding!
