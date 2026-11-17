# PhishGuard UFW Firewall Policy

PhishGuard uses UFW as the Ubuntu host firewall.

## Default Policies

- Deny incoming traffic by default.
- Allow outgoing traffic by default.

## Allowed Incoming Services

### OpenSSH

Port: 22/TCP

Purpose:
Allows secure remote administration of the Ubuntu server.

Command:

sudo ufw allow OpenSSH

### Nginx HTTP

Port: 80/TCP

Purpose:
Allows users to access PhishGuard through the Nginx reverse proxy.

Command:

sudo ufw allow "Nginx HTTP"

## Restricted Services

FastAPI/Uvicorn runs on:

127.0.0.1:8000

Port 8000 is not exposed through UFW and is not directly accessible from external clients.

## Current Deployment Path

Client
→ UFW
→ Nginx :80
→ FastAPI 127.0.0.1:8000
