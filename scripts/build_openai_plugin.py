#!/usr/bin/env python3
"""Build the OpenAI/ChatGPT plugin ZIP from this repo's root package files."""
import json, os, sys, zipfile

BUMP = "--bump" in sys.argv[1:]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p):
    with open(os.path.join(ROOT, p)) as f: return json.load(f)
plugin = load("plugin.json"); mcp = load("mcp.json")
if BUMP:
    parts = plugin.get("version","0.0.0").split(".")
    if len(parts) != 3 or not all(x.isdigit() for x in parts):
        print(f"cannot bump non-semver version {plugin.get('version')!r}"); sys.exit(1)
    parts[2] = str(int(parts[2]) + 1)
    plugin["version"] = ".".join(parts)
    with open(os.path.join(ROOT, "plugin.json"), "w") as f:
        json.dump(plugin, f, indent=2); f.write("\n")
    print(f"bumped plugin version to {plugin['version']}")
iface = plugin.get("extensions",{}).get("com.openai",{}).get("interface",{})
review = plugin.get("extensions",{}).get("com.openai",{}).get("review",{})
cases = review.get("test_cases",{})
errors = []
for field in ("displayName","shortDescription","longDescription","developerName","websiteURL","privacyPolicyURL","termsOfServiceURL","supportURL"):
    if not iface.get(field): errors.append(f"interface.{field} missing")
pos, neg = cases.get("positive",[]), cases.get("negative",[])
if len(pos) != 5: errors.append(f"review.test_cases.positive must be 5, got {len(pos)}")
if len(neg) != 3: errors.append(f"review.test_cases.negative must be 3, got {len(neg)}")
for i,c in enumerate(pos):
    for f in ("description","prompt","tools_triggered","expected_behavior"):
        if not c.get(f): errors.append(f"positive[{i}].{f} missing")
for i,c in enumerate(neg):
    for f in ("description","prompt","expected_behavior"):
        if not c.get(f): errors.append(f"negative[{i}].{f} missing")
demo = review.get("demo_recording_url","")
if not demo.startswith("https://"): errors.append("review.demo_recording_url must be https")
server = mcp.get("mcpServers",{}).get("pubnio",{})
auth = server.get("extensions",{}).get("com.openai",{}).get("auth",{})
if auth.get("type") != "oauth": errors.append("mcp auth.type must be oauth")
if auth.get("client",{}).get("mode") != "cimd": errors.append("mcp client.mode must be cimd")
files = ["plugin.json","mcp.json","skills/pnio/SKILL.md","assets/icon.png"]
for f in files:
    if not os.path.exists(os.path.join(ROOT,f)): errors.append(f"missing {f}")
if errors:
    print("INVALID plugin package:"); [print(" -",e) for e in errors]; sys.exit(1)
out = os.path.join(ROOT,"dist","pubnio-plugin.zip")
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED) as z:
    for f in files:
        info = zipfile.ZipInfo(f, date_time=(2026,1,1,0,0,0))
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, open(os.path.join(ROOT,f),"rb").read())
print(f"built {out} (plugin v{plugin.get('version')}, {len(pos)}+{len(neg)} test cases)")