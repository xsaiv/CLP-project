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

The temporary local rule ID 100001 was used during initial ModSecurity verification and is no longer loaded after CRS was successfully enabled.

## OWASP Core Rule Set

The OWASP Core Rule Set is enabled through:

Include /usr/share/modsecurity-crs/owasp-crs.load

CRS is currently operating while ModSecurity remains in DetectionOnly mode.

Controlled XSS and SQL injection test requests were used to confirm that CRS rules detect suspicious traffic and record events in the ModSecurity audit log.

Blocking and false-positive tuning are intentionally deferred to the next deployment phase.
