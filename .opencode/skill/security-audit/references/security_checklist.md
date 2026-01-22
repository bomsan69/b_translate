# Security Checklist for Chrome Extensions

## Sensitive Data Protection

### API Keys and Secrets
- [ ] Never hardcode API keys, tokens, or secrets in source code
- [ ] Use Chrome's `chrome.storage` for storing sensitive configuration
- [ ] Implement proper key rotation mechanisms
- [ ] Use environment variables or secure storage for development/testing
- [ ] Never expose API keys in client-side JavaScript

### Storage Security
- [ ] Use `chrome.storage.local` or `chrome.storage.sync` with encryption
- [ ] Sanitize data before storage to prevent XSS
- [ ] Implement access controls for stored data
- [ ] Regularly audit what data is stored and why

## Web Security Vulnerabilities

### Cross-Site Scripting (XSS)
- [ ] Never use `innerHTML` or `outerHTML` with untrusted data
- [ ] Use `textContent` instead of `innerHTML` for text content
- [ ] Sanitize user input before rendering
- [ ] Implement Content Security Policy (CSP)
- [ ] Use DOMPurify or similar library for HTML sanitization
- [ ] Avoid `eval()` and similar dynamic code execution
- [ ] Validate and escape user-generated content

### Cross-Site Request Forgery (CSRF)
- [ ] Implement anti-CSRF tokens for API calls
- [ ] Use SameSite cookie attributes
- [ ] Validate request origins
- [ ] Use `fetch` with proper credentials handling

### Input Validation
- [ ] Validate all user inputs on both client and server side
- [ ] Sanitize input before processing
- [ ] Implement length limits on input fields
- [ ] Use type checking for all parameters

## Chrome Extension Specific Security

### Manifest Security
- [ ] Use Manifest V3 (required for new extensions)
- [ ] Minimize `host_permissions` - use specific URLs instead of `<all_urls>`
- [ ] Use HTTPS instead of HTTP for all hosts
- [ ] Implement Content Security Policy (CSP)
- [ ] Only request necessary permissions
- [ ] Review and document each permission's purpose
- [ ] Use `activeTab` instead of `tabs` when possible

### Permissions Best Practices
- [ ] Use the principle of least privilege
- [ ] Request permissions only when needed (optional permissions)
- [ ] Document why each permission is required
- [ ] Consider using `declarativeNetRequest` instead of `webRequest`

### Content Scripts Security
- [ ] Isolate content scripts from page scripts
- [ ] Use `chrome.runtime.sendMessage` for secure communication
- [ ] Validate messages from web pages
- [ ] Avoid executing page scripts directly

### Background Service Workers
- [ ] Keep background scripts minimal
- [ ] Clean up event listeners properly
- [ ] Handle errors gracefully
- [ ] Avoid storing sensitive data in global variables

## Information Leakage

### Logging and Debugging
- [ ] Remove all `console.log`, `console.error` statements before production
- [ ] Avoid logging sensitive data (API keys, user data)
- [ ] Use error handling that doesn't expose stack traces
- [ ] Implement proper logging for security events only

### Error Handling
- [ ] Never expose stack traces to users
- [ ] Use generic error messages for security errors
- [ ] Log errors server-side, not client-side
- [ ] Implement proper error boundaries

### Data Exposure
- [ ] Minimize data sent to external APIs
- [ ] Use HTTPS for all network communications
- [ ] Implement request/response encryption
- [ ] Avoid sending sensitive data in query parameters

## Network Security

### API Communication
- [ ] Always use HTTPS for API calls
- [ ] Implement proper authentication and authorization
- [ ] Validate SSL certificates
- [ ] Use secure headers (CORS, X-Frame-Options, etc.)
- [ ] Implement rate limiting
- [ ] Cache responses appropriately

### CORS Configuration
- [ ] Configure CORS policies properly
- [ ] Use specific origins instead of `*`
- [ ] Allow only necessary HTTP methods
- [ ] Set appropriate CORS headers

## Privacy Protection

### User Data
- [ ] Collect only necessary user data
- [ ] Implement proper data retention policies
- [ ] Provide user consent mechanisms
- [ ] Allow users to export/delete their data
- [ ] Comply with GDPR, CCPA, and other privacy regulations

### Tracking and Analytics
- [ ] Inform users about analytics collection
- [ ] Provide opt-out mechanisms
- [ ] Anonymize data before sending to analytics
- [ ] Use privacy-focused analytics when possible

## Code Quality and Review

### Code Review Checklist
- [ ] All code has been reviewed for security issues
- [ ] Dependencies are up-to-date and free of vulnerabilities
- [ ] No debug code or comments in production
- [ ] Proper error handling implemented
- [ ] Input validation implemented everywhere

### Dependency Management
- [ ] Regularly update dependencies
- [ ] Use `npm audit` or similar tools
- [ ] Review security advisories for dependencies
- [ ] Remove unused dependencies

### Testing
- [ ] Security tests included in test suite
- [ ] Penetration testing performed
- [ ] Code coverage monitored
- [ ] Security tests run on every build

## Deployment and Distribution

### Release Checklist
- [ ] All secrets removed from source code
- [ ] Production environment properly configured
- [ ] Error monitoring and alerting set up
- [ ] Backup and recovery plans in place

### Post-Deployment
- [ ] Monitor for security events
- [ ] Set up incident response procedures
- [ ] Regular security audits scheduled
- [ ] Keep documentation up to date

## Common Security Pitfalls to Avoid

### Never Do This
- ❌ Hardcode API keys in JavaScript files
- ❌ Use `eval()` or `innerHTML` with user input
- ❌ Expose sensitive data in console logs
- ❌ Use `<all_urls>` in host_permissions
- ❌ Store passwords or secrets in chrome.storage without encryption
- ❌ Make HTTP requests instead of HTTPS
- ❌ Ignore CSP warnings
- ❌ Expose stack traces to users

### Always Do This
- ✅ Use Manifest V3
- ✅ Implement CSP headers
- ✅ Validate and sanitize all inputs
- ✅ Use secure storage for sensitive data
- ✅ Implement proper error handling
- ✅ Use HTTPS for all network requests
- ✅ Request minimum necessary permissions
- ✅ Regularly audit and update dependencies

## Tools and Resources

### Security Scanning Tools
- [OWASP ZAP](https://www.zaproxy.org/) - Web application security scanner
- [ESLint Security Plugin](https://github.com/nodesecurity/eslint-plugin-security) - JavaScript security linting
- [npm audit](https://docs.npmjs.com/cli/audit) - Dependency vulnerability scanner
- [Chrome Web Store Developer Dashboard](https://chrome.google.com/webstore/devconsole) - Extension security review

### Reference Documentation
- [Chrome Extension Security Best Practices](https://developer.chrome.com/docs/extensions/mv3/security/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/CSP)
- [Manifest V3 Migration Guide](https://developer.chrome.com/docs/extensions/mv3/intro/)

### Learning Resources
- [Chrome Extension Security Course](https://www.pluralsight.com/courses/chrome-extension-security)
- [Web Security Academy](https://portswigger.net/web-security)
- [OWASP Cheat Sheets](https://cheatsheetseries.owasp.org/)
