# Security Examples Demo

This demo simulates common attack vectors to show how web sandboxing provides protection.

## Security Scenarios Demonstrated

### 1. Data Exfiltration Prevention
Simulates malicious code attempting to send sensitive data (API keys, credentials) to an external server. The sandbox blocks these unauthorized transmissions.

### 2. Credential Harvesting Protection
Shows how sandboxing prevents code from harvesting environment variables and system information for transmission to attackers.

### 3. Command & Control (C2) Callback Prevention
Demonstrates blocking of malware attempting to establish communication with command-and-control servers.

### 4. DNS Tunneling Prevention
Simulates data exfiltration via DNS queries, a covert channel technique used to bypass network restrictions.

### 5. Supply Chain Attack Mitigation
Shows protection against compromised packages attempting to download additional malicious payloads.

## Running the Demo

```bash
python security_demo.py
```

## Understanding the Results

- ✓ PROTECTED: The sandbox successfully blocked the attack
- ⚠️ DANGER: The attack was not blocked (review configuration)

## Security Best Practices

1. **Enable sandbox by default**: Use sandboxing for all untrusted code
2. **Minimal allowlist**: Only permit absolutely necessary domains
3. **Regular audits**: Review blocked requests periodically
4. **Layer security**: Don't rely on sandboxing alone
5. **Monitor behavior**: Watch for suspicious patterns

## Real-World Implications

These simulated attacks represent real threats:

- **2021**: Codecov breach exposed credentials via modified scripts
- **2022**: PyPI packages caught stealing environment variables
- **2023**: NPM packages with C2 callbacks discovered

Web sandboxing helps prevent these types of attacks.

## Important Notes

All attack simulations in this demo are:
- Completely harmless
- For educational purposes only
- Using fake credentials and data
- Blocked by the sandbox (in proper configuration)

**Never run actual malicious code, even in a sandbox!**
