import sys

def get_req_id(line):
    parts = line.split()
    for p in parts:
        if p.startswith("req_id="):
            return int(p.split("=", 1)[1])
    return None


# ---------- 参数处理 ----------
if len(sys.argv) < 2:
    print("usage: python3 scripts/hw7_trace_cli.py <req_id>")
    sys.exit(1)

try:
    TARGET_REQ = int(sys.argv[1])
except ValueError:
    print("req_id must be an integer")
    sys.exit(1)


# ---------- 主逻辑 ----------
attempt = 0
timeout_cnt = 0
failed_cnt = 0
matched = 0

with open("data/app.log", "r", encoding="utf-8", errors="ignore") as f:
    for lineno, line in enumerate(f, start=1):
        if f"req_id={TARGET_REQ}" in line:
            matched += 1

            if "send packet" in line:
                attempt += 1
                print(f"---- attempt {attempt} ----")

            if "timeout waiting response" in line:
                timeout_cnt += 1
            if "request failed" in line:
                failed_cnt += 1

            print(lineno, line.strip())

if matched == 0:
    print(f"no lines found for req_id={TARGET_REQ}")
else:
    print(f"summary: timeout={timeout_cnt} failed={failed_cnt}")
