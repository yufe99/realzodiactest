#!/usr/bin/env python3
"""Deploy RealZodiacTest to Cloudflare Pages project zodiac-test.
Usage: deploy.py [preview|production]  (default preview)
Credential: custom.cloudflare surrogate only, in wrangler subprocess env."""
import os, shutil, subprocess, sys, tempfile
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
# Stage a clean copy: source/data files must never be publicly deployed
# (city scoring data would let visitors derive paid #1/#2 answers).
EXCLUDE = {"__pycache__", ".wrangler", "hidden-checks", "shots", ".git"}
def _ignore(dirpath, names):
    out = []
    for n in names:
        if n in EXCLUDE or n.endswith((".py", ".md")) or n in ("city-quiz-data.json", ".gitignore", ".assetsignore"):
            out.append(n)
    return out
staging = tempfile.mkdtemp(prefix="rzt-deploy-")
shutil.copytree(here, staging, dirs_exist_ok=True, ignore=_ignore)
cmd = ["npx", "-y", "wrangler@4", "pages", "deploy", ".", "--project-name", "zodiac-test",
       "--commit-dirty=true", "--branch", branch]
print("RUN", " ".join(cmd), "cwd", staging)
r = subprocess.run(cmd, env=env, cwd=staging, capture_output=True, text=True, timeout=900)
shutil.rmtree(staging, ignore_errors=True)
print(r.stdout[-4000:])
print(r.stderr[-2000:], file=sys.stderr)
sys.exit(r.returncode)
