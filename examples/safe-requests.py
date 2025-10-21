#!/usr/bin/env python3
"""
Examples of network requests that should be allowed in a properly
configured sandbox (when the domains are in the allowlist).
"""

import urllib.request
import json


def fetch_github_api():
    """
    Example: Fetching from GitHub API
    This should work if 'api.github.com' is in allowedDomains.
    """
    print("\n1. Fetching GitHub API...")
    try:
        with urllib.request.urlopen("https://api.github.com/") as response:
            data = response.read()
            print(f"   ✓ Success! Status: {response.status}")
            print(f"   API root endpoint accessible")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        print(f"   Tip: Add 'api.github.com' to allowedDomains")


def fetch_pypi_package_info():
    """
    Example: Fetching package info from PyPI
    This should work if 'pypi.org' is in allowedDomains.
    """
    print("\n2. Fetching PyPI package information...")
    try:
        url = "https://pypi.org/pypi/requests/json"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
            print(f"   ✓ Success! Package: {data['info']['name']}")
            print(f"   Version: {data['info']['version']}")
    except Exception as e:
        print(f"   ✗ Failed: {e}")
        print(f"   Tip: Add 'pypi.org' to allowedDomains")


def fetch_localhost():
    """
    Example: Fetching from localhost
    This demonstrates local development server access.
    """
    print("\n3. Accessing localhost...")
    try:
        with urllib.request.urlopen("http://localhost:8080/", timeout=2) as response:
            print(f"   ✓ Success! Local server is accessible")
    except urllib.error.URLError:
        print(f"   ℹ️  No server running on localhost:8080 (this is normal)")
    except Exception as e:
        print(f"   ✗ Failed: {e}")


def demonstrate_safe_patterns():
    """
    Demonstrate patterns for safe network requests in sandboxed environments.
    """
    print("""
╔══════════════════════════════════════════════════════════════════╗
║                    Safe Network Request Examples                 ║
║                                                                  ║
║  These examples show requests that should be allowed when       ║
║  the appropriate domains are in your sandbox allowlist.         ║
╚══════════════════════════════════════════════════════════════════╝
    """)

    fetch_github_api()
    fetch_pypi_package_info()
    fetch_localhost()

    print("""

💡 Key Takeaways:

1. **Explicit Allowlist**: Add only the domains you need
2. **Legitimate Use**: These are typical development/deployment needs
3. **Documentation**: Comment why each domain is allowed
4. **Regular Review**: Audit your allowlist periodically

📝 Example Configuration:

{
  "sandbox": {
    "enabled": true,
    "allowedDomains": [
      "api.github.com",      // Version control API
      "pypi.org",            // Python package index
      "localhost",           // Local development
      "127.0.0.1"            // Loopback
    ]
  }
}

✅ Best Practices:

- Start with minimal allowlist
- Add domains incrementally as needed
- Use specific domains, not broad wildcards
- Document the reason for each allowed domain
- Test your configuration with these examples
    """)


if __name__ == "__main__":
    demonstrate_safe_patterns()
