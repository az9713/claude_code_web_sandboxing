# Contributing to Claude Code Web Sandboxing Demo

Thank you for your interest in contributing! This project demonstrates security features, so we have some special guidelines.

## Code of Conduct

- ✅ Educational purposes only
- ✅ Demonstrate defensive security techniques
- ✅ Use fake/simulated attacks
- ❌ No actual malicious code
- ❌ No real credentials or secrets
- ❌ No offensive security tools

## How to Contribute

### Reporting Issues

Found a bug or have a suggestion? Please:

1. Check existing issues first
2. Provide clear description
3. Include steps to reproduce
4. Share your environment details

### Suggesting Enhancements

Have an idea for improvement?

1. Open an issue describing the enhancement
2. Explain the use case
3. Provide examples if possible

### Submitting Code

#### Before You Start

1. Fork the repository
2. Create a feature branch
3. Ensure your code follows our guidelines

#### Guidelines

**For New Demos:**

- Must be educational in nature
- Should demonstrate real security scenarios
- Use fake URLs and credentials only
- Include clear documentation
- Add appropriate warnings

**Code Style:**

- Follow PEP 8 for Python code
- Use clear, descriptive variable names
- Include docstrings for functions
- Add comments for complex logic

**Documentation:**

- Update README.md if needed
- Add demo-specific README files
- Include usage examples
- Document configuration requirements

#### Security Considerations

**IMPORTANT**: This is a security demonstration project.

✅ **DO:**
- Use fake/example URLs (e.g., `evil.example.com`)
- Use fake credentials (clearly marked as fake)
- Demonstrate defensive techniques
- Explain security concepts clearly
- Test in safe, isolated environments

❌ **DON'T:**
- Include actual malicious code
- Use real attacker infrastructure
- Include real secrets or credentials
- Demonstrate offensive techniques
- Enable actual attacks

#### Pull Request Process

1. Update documentation
2. Add tests if applicable
3. Ensure all demos run successfully
4. Update CHANGELOG.md
5. Submit PR with clear description

**PR Template:**

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New demo
- [ ] Documentation update
- [ ] Configuration example

## Testing
- [ ] Tested locally
- [ ] All demos run successfully
- [ ] Documentation updated

## Security Review
- [ ] No real malicious code
- [ ] Uses fake URLs/credentials only
- [ ] Educational purpose clear
```

### Testing Your Changes

Before submitting:

```bash
# Run all demos
python demos/1-network-restrictions/demo.py
python demos/2-security-examples/security_demo.py
python demos/3-use-cases/package_manager.py
python demos/3-use-cases/api_development.py

# Run examples
python examples/safe-requests.py
python examples/blocked-requests.py
python examples/real-world-scenarios.py
```

All should run without errors (network blocks are expected behavior).

## What to Contribute

### We're Looking For:

1. **New demo scenarios**
   - Real-world security incidents
   - Common attack patterns
   - Practical use cases

2. **Configuration examples**
   - Industry-specific configs
   - Tool-specific settings
   - Best practice templates

3. **Documentation improvements**
   - Clearer explanations
   - More examples
   - Better organization

4. **Bug fixes**
   - Correct errors
   - Improve reliability
   - Fix typos

### Ideas for Contributions:

- Add demos for other languages (JavaScript, Go, Rust)
- Create Jupyter notebook examples
- Add CI/CD configuration examples
- Write blog posts or tutorials
- Translate documentation
- Create video tutorials
- Add monitoring/logging examples

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/claude_code_web_sandboxing.git
cd claude_code_web_sandboxing

# Create feature branch
git checkout -b feature/your-feature-name

# Make changes and test

# Commit with clear message
git commit -m "Add: Description of changes"

# Push to your fork
git push origin feature/your-feature-name

# Open pull request
```

## Commit Message Guidelines

Use clear, descriptive commit messages:

```
Add: New demo for API security
Fix: Typo in configuration README
Update: Improve real-world scenarios
Docs: Clarify sandbox settings
```

Prefixes:
- `Add:` - New features or demos
- `Fix:` - Bug fixes
- `Update:` - Improvements to existing code
- `Docs:` - Documentation changes
- `Refactor:` - Code restructuring
- `Test:` - Test additions or changes

## Style Guide

### Python Code

```python
def demonstrate_security_feature():
    """
    Clear description of what this demonstrates.

    This should explain:
    - What security concept is shown
    - Why it matters
    - How sandboxing helps
    """
    print("Clear, user-friendly output")

    # Comment complex logic
    try:
        # Attempt action
        perform_action()
        print("✓ Success message")
    except Exception as e:
        print(f"✗ Expected failure: {e}")
```

### Documentation

- Use clear headings
- Include code examples
- Add tables for comparisons
- Use emojis sparingly for clarity
- Provide "why" not just "what"

### Demo Scripts

Must include:
1. Header docstring explaining purpose
2. Clear output showing what's happening
3. Summary of results
4. Educational takeaways
5. Configuration examples

## Questions?

Feel free to open an issue with the "question" label.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in the README.md file.

---

Thank you for helping make this educational resource better! 🎉
