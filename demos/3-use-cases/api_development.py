#!/usr/bin/env python3
"""
Use Case: Secure API Development and Testing

This demo shows how web sandboxing helps with API development by:
- Controlling which external APIs can be accessed
- Preventing accidental data leaks during testing
- Safely testing third-party API integrations
"""

import json
from urllib.request import Request, urlopen
from urllib.error import URLError
from datetime import datetime


class SecureAPIDevelopment:
    """Demonstrates secure API development practices with sandboxing."""

    def __init__(self):
        self.test_results = []

    def test_internal_api(self, endpoint, description):
        """Test an internal/local API endpoint."""
        print(f"\n🔵 Testing internal endpoint: {description}")
        print(f"   URL: {endpoint}")

        try:
            response = urlopen(endpoint, timeout=2)
            data = response.read()
            print(f"   ✓ SUCCESS: Internal APIs are accessible")
            return True
        except Exception as e:
            print(f"   ⚠️  Note: {type(e).__name__}: {e}")
            print(f"   (This is expected if no local server is running)")
            return False

    def test_allowed_external_api(self, endpoint, description):
        """Test an allowed external API (should be in allowlist)."""
        print(f"\n🟢 Testing allowed external API: {description}")
        print(f"   URL: {endpoint}")

        try:
            req = Request(endpoint, headers={'User-Agent': 'SecureAPIDev/1.0'})
            response = urlopen(req, timeout=5)
            print(f"   ✓ SUCCESS: Allowed API is accessible")
            print(f"   Status: {response.status}")
            return True
        except URLError as e:
            print(f"   ✗ BLOCKED: {e.reason}")
            print(f"   Tip: Add this domain to allowedDomains in settings")
            return False
        except Exception as e:
            print(f"   ✗ ERROR: {e}")
            return False

    def test_blocked_analytics(self):
        """
        Demonstrate blocking of analytics/tracking APIs.

        During development, you might not want test data sent to
        production analytics services.
        """
        print(f"\n🔴 Testing analytics blocking (prevent test data pollution)")

        analytics_services = [
            "https://analytics.google.com/collect",
            "https://api.mixpanel.com/track",
            "https://api.segment.io/v1/track",
        ]

        blocked_count = 0
        for service in analytics_services:
            print(f"\n   Testing: {service}")

            # Simulate analytics event
            event_data = json.dumps({
                "event": "test_event",
                "timestamp": datetime.now().isoformat(),
                "properties": {"environment": "development"}
            }).encode()

            try:
                req = Request(service, data=event_data,
                            headers={'Content-Type': 'application/json'})
                response = urlopen(req, timeout=5)
                print(f"   ⚠️  WARNING: Test data sent to production analytics!")
            except URLError as e:
                print(f"   ✓ BLOCKED: Preventing test data pollution")
                blocked_count += 1
            except Exception as e:
                print(f"   ✓ BLOCKED: {type(e).__name__}")
                blocked_count += 1

        print(f"\n   Result: {blocked_count}/{len(analytics_services)} analytics services blocked")
        return blocked_count

    def test_third_party_api_safely(self):
        """
        Demonstrate safe third-party API integration testing.

        When integrating new APIs, sandboxing ensures:
        - Only the intended API is contacted
        - No unexpected external calls
        - Data stays within approved boundaries
        """
        print(f"\n🟡 Testing third-party API integration safely")

        print(f"\n   Scenario: Integrating a new payment processor API")
        print(f"   ─────────────────────────────────────────────────")

        # Test cases for payment API integration
        test_cases = [
            {
                "name": "Legitimate payment API",
                "url": "https://api.stripe.com/v1/charges",
                "should_allow": True,
                "note": "Add to allowlist for payment processing"
            },
            {
                "name": "Unexpected tracking call",
                "url": "https://tracking.random-service.com/log",
                "should_allow": False,
                "note": "Potentially malicious third-party tracking"
            },
            {
                "name": "Data aggregator service",
                "url": "https://data-broker.com/collect",
                "should_allow": False,
                "note": "Unwanted data sharing"
            }
        ]

        for test in test_cases:
            print(f"\n   Testing: {test['name']}")
            print(f"   URL: {test['url']}")
            print(f"   Expected: {'ALLOW' if test['should_allow'] else 'BLOCK'}")

            try:
                req = Request(test['url'], headers={'User-Agent': 'PaymentIntegration/1.0'})
                response = urlopen(req, timeout=5)

                if test['should_allow']:
                    print(f"   ✓ Result: Allowed (as expected)")
                else:
                    print(f"   ⚠️  Result: Allowed (UNEXPECTED - review allowlist!)")

            except Exception as e:
                if not test['should_allow']:
                    print(f"   ✓ Result: Blocked (as expected)")
                else:
                    print(f"   ✗ Result: Blocked (add to allowlist)")

            print(f"   Note: {test['note']}")

    def demonstrate_data_leak_prevention(self):
        """
        Show how sandboxing prevents accidental data leaks during testing.
        """
        print(f"\n🔒 Demonstrating data leak prevention")

        # Simulate accidentally using production config in dev
        print(f"\n   Scenario: Developer accidentally uses production config")
        print(f"   ────────────────────────────────────────────────────────")

        sensitive_data = {
            "customer_email": "user@example.com",
            "order_id": "ORD-12345",
            "amount": 99.99,
            "test_mode": False  # Oops! Should be True
        }

        production_endpoints = [
            "https://api.production-service.com/orders",
            "https://webhook.production-app.com/events",
        ]

        print(f"\n   Attempting to send test data to production endpoints...")

        for endpoint in production_endpoints:
            print(f"\n   Endpoint: {endpoint}")

            try:
                data = json.dumps(sensitive_data).encode()
                req = Request(endpoint, data=data,
                            headers={'Content-Type': 'application/json'})
                response = urlopen(req, timeout=5)

                print(f"   ⚠️  DANGER: Test data sent to production!")

            except Exception as e:
                print(f"   ✓ PROTECTED: Sandbox prevented production data leak")
                print(f"   The test data was not sent")

    def run_demo(self):
        """Run the complete API development security demo."""
        print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║          Secure API Development with Web Sandboxing             ║
    ║                                                                  ║
    ║  Control external API access during development and testing     ║
    ╚══════════════════════════════════════════════════════════════════╝
        """)

        print("\n" + "="*70)
        print("SCENARIO 1: Internal vs External APIs")
        print("="*70)

        self.test_internal_api("http://localhost:8000/api/health", "Health check endpoint")
        self.test_allowed_external_api("https://api.github.com/", "GitHub API")

        print("\n" + "="*70)
        print("SCENARIO 2: Preventing Analytics Data Pollution")
        print("="*70)

        blocked = self.test_blocked_analytics()

        print("\n" + "="*70)
        print("SCENARIO 3: Safe Third-Party Integration Testing")
        print("="*70)

        self.test_third_party_api_safely()

        print("\n" + "="*70)
        print("SCENARIO 4: Data Leak Prevention")
        print("="*70)

        self.demonstrate_data_leak_prevention()

        # Summary
        print("\n" + "="*70)
        print("API DEVELOPMENT BEST PRACTICES WITH SANDBOXING")
        print("="*70)

        print("""

    ✓ Benefits for API Development:

    1. **Controlled Testing**: Only access approved APIs during development
    2. **Prevent Data Leaks**: Block accidental production data transmission
    3. **Analytics Isolation**: Keep test data out of production analytics
    4. **Safe Integration**: Test third-party APIs without unexpected calls
    5. **Debugging**: Clearly see which external calls are attempted

    📝 Recommended Configuration:

    {
      "sandbox": {
        "enabled": true,
        "allowedDomains": [
          "localhost",
          "127.0.0.1",
          "api.github.com",           // Version control
          "api.stripe.com",            // If testing payments
          "*.test-environment.com"     // Your test services
        ],
        "blockedDomains": [
          "analytics.google.com",      // Block analytics in dev
          "*.production-domain.com"    // Block production services
        ]
      }
    }

    💡 Development Workflow:

    1. Start with minimal allowlist (localhost only)
    2. Add APIs as needed for specific features
    3. Use environment variables for API endpoints
    4. Review blocked requests regularly
    5. Update allowlist intentionally, not reactively

    🎯 This prevents:
    - Sending test/debug data to production
    - Accidentally hitting production APIs
    - Unknown third-party tracking
    - Data exfiltration by compromised dependencies
        """)


if __name__ == "__main__":
    demo = SecureAPIDevelopment()
    demo.run_demo()
