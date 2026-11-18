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

## CRS Enforcement

After verification in DetectionOnly mode, ModSecurity was changed to
SecRuleEngine On.

Normal PhishGuard requests were tested before and after enforcement.

Controlled XSS and SQL injection requests were detected by OWASP CRS and
blocked by the WAF, while normal application traffic remained accessible.

The ModSecurity audit log is used to review CRS rule matches and blocking
decisions.

False-positive tuning is performed using targeted rule exclusions rather
than modifying the OWASP CRS rules directly.

No application-specific CRS exclusions were required during the initial
normal-traffic regression test.

## Reverse Proxy Client Information

Nginx forwards client information to FastAPI using X-Real-IP and
X-Forwarded-For headers.

Uvicorn accepts proxy headers only from the local Nginx proxy at 127.0.0.1.
This allows application security controls such as rate limiting and security
logging to use proxied client information without trusting arbitrary remote
proxy headers.

## Standalone Deployment Verification

PhishGuard was tested after a full Ubuntu reboot to verify that the application can operate without manually starting the backend or using VS Code Live Server.

The FastAPI backend is managed by systemd and automatically starts at boot. Nginx serves the frontend over HTTPS and proxies API requests to FastAPI on 127.0.0.1:8000.

The application was successfully accessed through https://phishguard.local after reboot.

Post-reboot regression testing confirmed that Home, Analyze, Login, Dashboard, History, Logout, and export functionality remained operational.

UFW remained active with OpenSSH and Nginx Full allowed, while FastAPI port 8000 remained accessible only from localhost.

ModSecurity with OWASP CRS remained enabled after reboot. Controlled XSS and SQL injection requests were blocked with HTTP 403 responses while legitimate application traffic remained accessible.
