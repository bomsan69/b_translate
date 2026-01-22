#!/usr/bin/env python3
"""Security audit script for Chrome extensions and web applications."""

import re
import json
import sys
from pathlib import Path
from dataclasses import dataclass
from typing import List


@dataclass
class SecurityIssue:
    severity: str
    category: str
    file_path: str
    line: int
    message: str
    code_snippet: str = ""


class SecurityAuditor:
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        self.issues: List[SecurityIssue] = []

    def audit(self) -> List[SecurityIssue]:
        print("\n🔍 Starting Security Audit...")
        print("=" * 60)

        self.check_sensitive_data()
        self.check_information_leakage()
        self.check_xss_vulnerabilities()
        self.check_manifest_security()
        self.check_chrome_extension_permissions()

        self.generate_report()
        return self.issues

    def check_sensitive_data(self):
        print("\n🔑 Checking for sensitive data leaks...")
        patterns = {
            'api_key': r'(api[_-]?key\s*[=:]\s*["\'])([a-zA-Z0-9_-]{20,})(["\'])',
            'api_token': r'(api[_-]?token\s*[=:]\s*["\'])([a-zA-Z0-9_-]{20,})(["\'])',
            'secret': r'(secret\s*[=:]\s*["\'])([a-zA-Z0-9_-]{20,})(["\'])',
            'password': r'(password\s*[=:]\s*["\'])([a-zA-Z0-9_\-\.@#$%^&*!?]{8,})(["\'])',
            'bearer_token': r'(bearer\s+[a-zA-Z0-9_-]{30,})',
        }

        js_files = list(self.project_root.rglob('*.js'))
        json_files = list(self.project_root.rglob('*.json'))
        
        for file_path in js_files + json_files:
            if 'node_modules' in str(file_path):
                continue
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    
                for line_num, line in enumerate(lines, 1):
                    for pattern_name, pattern in patterns.items():
                        matches = re.finditer(pattern, line, re.IGNORECASE)
                        for match in matches:
                            self.issues.append(SecurityIssue(
                                severity='HIGH',
                                category='SENSITIVE_DATA',
                                file_path=str(file_path.relative_to(self.project_root)),
                                line=line_num,
                                message=f"Potential {pattern_name} exposure",
                                code_snippet=line.strip()
                            ))
            except Exception as e:
                print(f"  Error reading {file_path}: {e}")

    def check_information_leakage(self):
        print("\n📡 Checking for information leakage...")
        js_files = list(self.project_root.rglob('*.js'))
        
        for file_path in js_files:
            if 'node_modules' in str(file_path):
                continue
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    
                for line_num, line in enumerate(lines, 1):
                    line = line.strip()
                    
                    if re.search(r'console\.(log|warn|error|info|debug)\s*\([^)]*\)', line):
                        self.issues.append(SecurityIssue(
                            severity='LOW',
                            category='INFO_LEAKAGE',
                            file_path=str(file_path.relative_to(self.project_root)),
                            line=line_num,
                            message="Console logging detected - may expose sensitive information",
                            code_snippet=line
                        ))
                    
                    if re.search(r'throw\s+(new\s+)?Error\s*\([^)]*\)', line):
                        self.issues.append(SecurityIssue(
                            severity='MEDIUM',
                            category='INFO_LEAKAGE',
                            file_path=str(file_path.relative_to(self.project_root)),
                            line=line_num,
                            message="Error thrown with potentially sensitive message",
                            code_snippet=line
                        ))
            except Exception as e:
                print(f"  Error reading {file_path}: {e}")

    def check_xss_vulnerabilities(self):
        print("\n🛡️ Checking for XSS vulnerabilities...")
        html_files = list(self.project_root.rglob('*.html'))
        js_files = list(self.project_root.rglob('*.js'))
        
        dangerous_patterns = [
            (r'innerHTML\s*=', "Direct innerHTML assignment - XSS risk"),
            (r'outerHTML\s*=', "Direct outerHTML assignment - XSS risk"),
            (r'insertAdjacentHTML\s*\(', "Direct HTML insertion - XSS risk"),
            (r'eval\s*\(', "eval() usage - code injection risk"),
            (r'document\.write\s*\(', "document.write() - XSS risk"),
            (r'\.html\s*\(', "jQuery .html() - XSS risk"),
        ]

        for file_path in html_files + js_files:
            if 'node_modules' in str(file_path):
                continue
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    
                for line_num, line in enumerate(lines, 1):
                    for pattern, message in dangerous_patterns:
                        if re.search(pattern, line):
                            self.issues.append(SecurityIssue(
                                severity='HIGH',
                                category='XSS',
                                file_path=str(file_path.relative_to(self.project_root)),
                                line=line_num,
                                message=message,
                                code_snippet=line.strip()
                            ))
            except Exception as e:
                print(f"  Error reading {file_path}: {e}")

    def check_manifest_security(self):
        print("\n🔒 Checking manifest.json security...")
        manifest_path = self.project_root / 'manifest.json'
        if not manifest_path.exists():
            return
        
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)
            
            if 'manifest_version' not in manifest:
                self.issues.append(SecurityIssue(
                    severity='MEDIUM',
                    category='CHROME_EXTENSION',
                    file_path='manifest.json',
                    line=1,
                    message="Missing manifest_version",
                    code_snippet=""
                ))
            elif manifest['manifest_version'] != 3:
                self.issues.append(SecurityIssue(
                    severity='MEDIUM',
                    category='CHROME_EXTENSION',
                    file_path='manifest.json',
                    line=1,
                    message=f"Using manifest version {manifest['manifest_version']}, recommend version 3",
                    code_snippet=""
                ))
            
            if 'host_permissions' in manifest:
                for perm in manifest['host_permissions']:
                    if '<all_urls>' in perm:
                        self.issues.append(SecurityIssue(
                            severity='HIGH',
                            category='CHROME_EXTENSION',
                            file_path='manifest.json',
                            line=1,
                            message="Broad host_permission: <all_urls> - consider restricting",
                            code_snippet=f"host_permissions: {perm}"
                        ))
                    elif 'http://' in perm and not perm.startswith('http://localhost'):
                        self.issues.append(SecurityIssue(
                            severity='MEDIUM',
                            category='CHROME_EXTENSION',
                            file_path='manifest.json',
                            line=1,
                            message=f"Insecure protocol: {perm} - consider HTTPS",
                            code_snippet=f"host_permissions: {perm}"
                        ))

            if 'content_security_policy' not in manifest:
                self.issues.append(SecurityIssue(
                    severity='MEDIUM',
                    category='CHROME_EXTENSION',
                    file_path='manifest.json',
                    line=1,
                    message="Missing Content Security Policy (CSP)",
                    code_snippet=""
                ))
            
        except Exception as e:
            print(f"  Error parsing manifest.json: {e}")

    def check_chrome_extension_permissions(self):
        print("\n🔐 Checking Chrome extension permissions...")
        manifest_path = self.project_root / 'manifest.json'
        if not manifest_path.exists():
            return
        
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                manifest = json.load(f)
            
            dangerous_permissions = {
                'activeTab': 'Can access all tabs when activated',
                'tabs': 'Can access all tabs data',
                'bookmarks': 'Can access bookmarks',
                'history': 'Can access browsing history',
                'cookies': 'Can access cookies',
                'storage': 'Can access storage',
                'webRequest': 'Can intercept web requests',
                'webRequestBlocking': 'Can block web requests',
            }
            
            if 'permissions' in manifest:
                for perm in manifest['permissions']:
                    if perm in dangerous_permissions:
                        self.issues.append(SecurityIssue(
                            severity='MEDIUM',
                            category='CHROME_EXTENSION',
                            file_path='manifest.json',
                            line=1,
                            message=f"Permission '{perm}': {dangerous_permissions[perm]}",
                            code_snippet=f"permissions: {perm}"
                        ))
        except Exception as e:
            print(f"  Error checking permissions: {e}")

    def generate_report(self):
        print("\n" + "=" * 60)
        print("📊 SECURITY AUDIT REPORT")
        print("=" * 60)
        
        if not self.issues:
            print("\n✅ No security issues found!")
            return
        
        severity_counts = {'HIGH': 0, 'MEDIUM': 0, 'LOW': 0}
        category_counts = {}
        
        for issue in self.issues:
            severity_counts[issue.severity] += 1
            category_counts[issue.category] = category_counts.get(issue.category, 0) + 1
        
        print(f"\nSummary: {len(self.issues)} issues found")
        print(f"  🔴 HIGH: {severity_counts['HIGH']}")
        print(f"  🟡 MEDIUM: {severity_counts['MEDIUM']}")
        print(f"  🟢 LOW: {severity_counts['LOW']}")
        
        print("\nBy category:")
        for cat, count in category_counts.items():
            print(f"  {cat}: {count}")
        
        print("\n" + "-" * 60)
        print("DETAILED FINDINGS:")
        print("-" * 60)
        
        for i, issue in enumerate(self.issues, 1):
            emoji = {'HIGH': '🔴', 'MEDIUM': '🟡', 'LOW': '🟢'}[issue.severity]
            print(f"\n{emoji} [{issue.severity}] {issue.category} #{i}")
            print(f"   File: {issue.file_path}:{issue.line}")
            print(f"   Issue: {issue.message}")
            if issue.code_snippet:
                print(f"   Code: {issue.code_snippet[:100]}")
        
        print("\n" + "=" * 60)


def main():
    if len(sys.argv) > 1:
        project_root = sys.argv[1]
    else:
        project_root = '.'
    
    auditor = SecurityAuditor(project_root)
    issues = auditor.audit()
    
    if any(issue.severity == 'HIGH' for issue in issues):
        sys.exit(1)
    elif issues:
        sys.exit(2)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
