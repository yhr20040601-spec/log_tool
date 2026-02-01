from collections import Counter

LOG_FILE = "app.log"

counter = Counter()

with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "send packet" in line:
            counter["send"] += 1
        if "WARN timeout waiting response" in line:
            counter["timeout"] += 1
        if "bad checksum" in line:
            counter["bad_checksum"] += 1
        if "request success" in line:
            counter["success"] += 1
        if "reconnect begin" in line:
            counter["reconnect"] += 1

send = counter["send"]
timeout = counter["timeout"]
bad = counter["bad_checksum"]
success = counter["success"]
reconnect = counter["reconnect"]

print("send =", send)
print("timeout =", timeout)
print("bad_checksum =", bad)
print("success =", success)
print("reconnect =", reconnect)

if send > 0:
    print(f"timeout_rate = {timeout}/{send} = {timeout/send:.2%}")
    print(f"bad_checksum_rate = {bad}/{send} = {bad/send:.2%}")
    print(f"success_rate = {success}/{send} = {success/send:.2%}")
