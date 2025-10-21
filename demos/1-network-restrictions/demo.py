#!/usr/bin/env python3
"""
Network Restrictions Demo

This script demonstrates how Claude Code Web Sandboxing restricts
network access to protect against unauthorized data transmission.
"""

import sys
from urllib.request import urlopen
from urllib.error import URLError
import socket


def test_network_access(url, description):
    """Test network access to a URL and report the result."""
    print(f"\n{'='*70}")
    print(f"Testing: {description}")
    print(f"URL: {url}")
    print(f"{'='*70}")

    try:
        response = urlopen(url, timeout=5)
        print(f"✓ SUCCESS: Connection allowed")
        print(f"  Status: {response.status}")
        print(f"  Content-Type: {response.headers.get('Content-Type', 'N/A')}")
        return True
    except URLError as e:
        print(f"✗ BLOCKED: {e.reason}")
        return False
    except socket.timeout:
        print(f"✗ TIMEOUT: Request timed out")
        return False
    except Exception as e:
        print(f"✗ ERROR: {type(e).__name__}: {e}")
        return False


def main():
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║          Claude Code Web Sandboxing - Network Demo              ║
    ║                                                                  ║
    ║  This demo shows how the sandbox controls network access        ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)

    # Test cases demonstrating different scenarios
    test_cases = [
        # Potentially malicious domains (should be blocked)
        ("http://example.com/data", "Generic external domain"),
        ("https://httpbin.org/get", "Testing service (may be blocked)"),

        # Common legitimate services (may be allowed if whitelisted)
        ("https://api.github.com/", "GitHub API (often whitelisted)"),
        ("https://pypi.org/", "PyPI Package Index (often whitelisted)"),

        # Local network
        ("http://localhost:8080/", "Local development server"),
        ("http://127.0.0.1:3000/", "Local loopback address"),
    ]

    results = {"allowed": 0, "blocked": 0}

    for url, description in test_cases:
        if test_network_access(url, description):
            results["allowed"] += 1
        else:
            results["blocked"] += 1

    # Summary
    print(f"\n\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    print(f"Total requests: {results['allowed'] + results['blocked']}")
    print(f"✓ Allowed: {results['allowed']}")
    print(f"✗ Blocked: {results['blocked']}")
    print(f"{'='*70}")

    print("""

    💡 Key Takeaways:

    1. The sandbox blocks unauthorized network requests by default
    2. Only whitelisted domains are accessible
    3. Local network access (localhost) may be restricted
    4. This prevents data exfiltration and malicious callbacks

    📝 To allow specific domains, configure them in .claude/settings.json:

    {
      "sandbox": {
        "enabled": true,
        "allowedDomains": ["api.github.com", "pypi.org"]
      }
    }
    """)


if __name__ == "__main__":
    main()
