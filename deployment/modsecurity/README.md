# PhishGuard ModSecurity Configuration

PhishGuard uses ModSecurity v3 with the Nginx connector as a web application firewall layer.

## Current Mode

ModSecurity is initially configured in:

SecRuleEngine DetectionOnly

DetectionOnly mode allows requests to be inspected and logged without disruptive blocking actions.

This mode is used before enabling the OWASP Core Rule Set so legitimate PhishGuard traffic can be verified first.

## Nginx Integration

The PhishGuard Nginx server enables ModSecurity with:

modsecurity on;
modsecurity_rules_file /etc/nginx/modsecurity_includes.conf;

## Audit Logging

Relevant ModSecurity transactions are recorded in:

/var/log/nginx/modsec_audit.log

## Local Test Rule

A temporary controlled rule with ID 100001 is used to verify that ModSecurity is inspecting requests and writing security events.

The rule triggers when:

modsec_test=1

is supplied as a query parameter.

The rule logs the event but does not block the request.

## OWASP CRS

The OWASP Core Rule Set is intentionally not enabled during this phase.

CRS will be installed and configured during Week 8 Day 4.
