---
name: security-audit
description: 'Comprehensive security auditing for Chrome extensions and web applications. Use when Claude needs to perform security checks on code, identify vulnerabilities, or audit Chrome extension manifests. Triggered by requests like security checks, vulnerability assessment, manifest.json review, or any security-related code review task.'
---

# Security Audit

## Quick Start

Run the automated security audit script:

```bash
python3 .opencode/skill/security-audit/scripts/security_audit.py
```

This scans the entire project and generates a security report with findings categorized by severity (HIGH/MEDIUM/LOW).

## Security Checks

The audit performs comprehensive security checks across these categories:

### Sensitive Data
- Hardcoded API keys, tokens, and secrets
- Passwords and credentials in source code
- Unencrypted sensitive data in storage

### Web Security Vulnerabilities
- XSS vulnerabilities (innerHTML, eval(), document.write)
- Input validation issues
- Unsafe HTML insertion

### Chrome Extension Security
- Manifest version and permissions
- Host permissions (broad vs specific)
- Content Security Policy (CSP)
- Chrome extension API usage

### Information Leakage
- Console logging of sensitive data
- Error messages exposing details
- Debug code in production

## Manual Security Checklist

For thorough security review, see [security_checklist.md](references/security_checklist.md) which covers:

- Sensitive Data Protection
- Web Security Vulnerabilities
- Chrome Extension Specific Security
- Information Leakage
- Network Security
- Privacy Protection
- Code Quality and Review

## Using the Audit Script

### Run on current directory:
```bash
python3 .opencode/skill/security-audit/scripts/security_audit.py
```

### Run on specific directory:
```bash
python3 .opencode/skill/security-audit/scripts/security_audit.py /path/to/project
```

### Exit codes:
- `0` - No issues found
- `1` - HIGH severity issues found
- `2` - MEDIUM/LOW severity issues found

## Interpreting Results

### Severity Levels:
- 🔴 **HIGH**: Critical security issues requiring immediate attention (e.g., hardcoded API keys, XSS vulnerabilities)
- 🟡 **MEDIUM**: Important security issues that should be addressed (e.g., broad permissions, missing CSP)
- 🟢 **LOW**: Minor security recommendations (e.g., console logging, debug statements)

### Common Findings:
- **SENSITIVE_DATA**: API keys, tokens, or secrets exposed in code
- **XSS**: Cross-site scripting vulnerabilities
- **CHROME_EXTENSION**: Chrome extension-specific issues (permissions, manifest)
- **INFO_LEAKAGE**: Information exposed through logging or error messages

## Best Practices

### Always:
- Use Manifest V3 for Chrome extensions
- Implement Content Security Policy
- Validate and sanitize all user inputs
- Store sensitive data securely (chrome.storage with encryption)
- Use HTTPS for all network communications
- Request minimum necessary permissions

### Never:
- Hardcode API keys in JavaScript
- Use `innerHTML` with untrusted data
- Log sensitive information
- Use `<all_urls>` in host_permissions
- Store secrets without encryption

## Remediation

For each finding:

1. **HIGH priority**: Fix immediately before deployment
2. **MEDIUM priority**: Address in next release or before major deployment
3. **LOW priority**: Address when convenient, but don't ignore

Review [security_checklist.md](references/security_checklist.md) for detailed remediation guidance for each category.

## Resources

- **scripts/security_audit.py**: Automated security audit script
- **references/security_checklist.md**: Comprehensive security checklist with detailed guidelines

## Additional Tools

For more comprehensive security testing, consider:

- **OWASP ZAP**: Web application security scanner
- **ESLint Security Plugin**: JavaScript security linting
- **npm audit**: Dependency vulnerability scanning
- **Chrome Web Store Developer Dashboard**: Extension security review
