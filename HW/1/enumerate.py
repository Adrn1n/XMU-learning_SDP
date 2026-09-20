# -*- coding: utf-8 -*-
import os, json, subprocess, datetime, io, sys

R = "/workspace/1"
out = {"R": R, "now": datetime.datetime.now().isoformat()}

def sh(c, **kw):
    try:
        r = subprocess.run(c, shell=True, capture_output=True, text=True, cwd=kw.get("cwd", R))
        return (r.stdout or ""), (r.stderr or "")
    except Exception as e:
        return "", str(e)

# GIT state
o, e = sh("git log --oneline -30 2>&1 | head -40")
out["git_log"] = o
o, e = sh("git status --short 2>&1 | head -50")
out["git_status"] = o

# list all top-level entries
o, e = sh("ls -la")
out["root_ls"] = o

# Recent experiments/reports
o, e = sh("ls -lat examples/bonbon/ 2>/dev/null | head -20")
out["bonbon_ls"] = o
o, e = sh("ls -lat /workspace/1 2>/dev/null | head -30")
out["workspace1_ls"] = o
o, e = sh("ls -la reports/ 2>/dev/null | head -30")
out["reports_ls"] = o
o, e = sh("find . -maxdepth 2 -name '*.md' -not -path './code/*' 2>/dev/null | head -50")
out["md_files"] = o

with open("/tmp/enum_1.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("DONE")

py = open("/tmp/enum_1.json", encoding="utf-8").read()
open("/tmp/enum_1_view.md", "w", encoding="utf-8").write("t " + "\n\n---\n\n".join(f"## {k}" for k in out.keys()))
# write compact
buf = []
for k, v in out.items():
    buf.append(f"===== {k} =====")
    buf.append(str(v))
open("/tmp/enum_1.txt", "w", encoding="utf-8").write("\n".join(buf))
print("WROTE /tmp/enum_1.txt and /tmp/enum_1.json")
