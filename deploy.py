#!/usr/bin/env python3
"""Deploy RealZodiacTest to Cloudflare Pages project zodiac-test.
Usage: deploy.py [preview|production]  (default preview)
Credential: custom.cloudflare surrogate only, in wrangler subprocess env."""
import os, subprocess, sys
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import dynamic_credential_entry
ACCOUNT_ID = "c36fad76879a30493dbdc77c12c7428c"
mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
branch = "main" if mode == "production" else "preview"
entry = dynamic_credential_entry("custom.cloudflare")
token = str(entry["surrogate"]).strip()
assert token.startswith("hsurr:"), "credential surrogate missing"
env = dict(os.environ, CLOUDFLARE_API_TOKEN=token, CLOUDFLARE_ACCOUNT_ID=ACCOUNT_ID)
here = os.path.dirname(os.path.abspath(__file__))
cmd = ["npx", "-y", "wrangler@4", "pages", "deploy", ".", "--project-name", "zodiac-test",
       "--commit-dirty=true", "--branch", branch]
print("RUN", " ".join(cmd), "cwd", here)
r = subprocess.run(cmd, env=env, cwd=here, capture_output=True, text=True, timeout=900)
print(r.stdout[-4000:])
print(r.stderr[-2000:], file=sys.stderr)
sys.exit(r.returncode)
