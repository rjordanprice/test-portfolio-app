# Twingate Setup Guide

Twingate provides zero-trust access to your personal server apps without exposing ports.

## 1. Install Twingate Connector on Your Server

```bash
# On your personal server (Ubuntu/Debian)
curl -s https://binaries.twingate.com/client/linux/install.sh | sudo bash

# Install the connector (you'll get a token from Twingate admin)
sudo twingate setup --headless
```

## 2. Create Twingate Network

1. Go to [Twingate Admin Console](https://admin.twingate.com)
2. Create a new network (e.g., "homelab")
3. Add a connector and copy the token
4. Run the connector setup on your server

## 3. Add Resources

In Twingate admin, add resources pointing to your server:

```
Resource: test-portfolio-app
Address: localhost:8000 (on your server)
Ports: 8000
```

Twingate will create a DNS entry: `test-portfolio-app.local.twingate.net`

## 4. Install Twingate Client

On your laptop/phone:
- Download Twingate client
- Connect to your network
- Access `http://test-portfolio-app.local.twingate.net` - it tunnels to your server!

## 5. Verify Setup

```bash
# On your server - check connector is running
sudo systemctl status twingate-connector

# From your local machine (with Twingate client connected)
curl http://test-portfolio-app.local.twingate.net/health
```

## Why Twingate?

✅ **No open ports** - your apps bind to localhost only
✅ **Zero trust** - every connection authenticated
✅ **No reverse proxy** - simpler architecture
✅ **Works anywhere** - access from any device with client
✅ **Free tier** - sufficient for personal use

## Alternative: VPS with Public IP

If using a VPS with public IP and you prefer simplicity:
- Bind to `0.0.0.0:8000` instead of `127.0.0.1:8000`
- Use UFW to restrict access
- Skip Twingate, but less secure!
