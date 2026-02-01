import random
import time
from datetime import datetime

# 这是一份“更像真实系统”的日志生成器：
# 模拟：建立连接 -> 多轮 request/response -> 可能丢包/超时 -> 触发重连

def now():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log(f, level, msg):
    f.write(f"{now()} {level} {msg}\n")

random.seed(42)

TOTAL_ROUNDS = 50          # 总共跑多少轮请求
P_TIMEOUT = 0.18           # 一轮里发生超时的概率
P_BAD_CHECKSUM = 0.08      # 一轮里发生校验错误概率（表示收到但内容坏了）

with open("app.log", "a", encoding="utf-8") as f:
    conn_id = 1
    log(f, "INFO", f"connect ok conn_id={conn_id}")

    for i in range(1, TOTAL_ROUNDS + 1):
        req_id = i

        # 1) 发送请求
        log(f, "INFO", f"send packet req_id={req_id} size={random.randint(20,120)}B")

        # 2) 等待响应（真实系统经常会打这种日志）
        log(f, "DEBUG", f"waiting response req_id={req_id}")

        # 3) 可能发生异常：timeout / bad checksum / 正常收到
        r = random.random()

        if r < P_TIMEOUT:
            # 超时：先 WARN 再 ERROR，然后触发重连
            log(f, "WARN",  f"timeout waiting response req_id={req_id} after=200ms")
            log(f, "ERROR", f"request failed req_id={req_id} reason=timeout")
            log(f, "INFO",  "reconnect begin")
            conn_id += 1
            log(f, "INFO",  f"connect ok conn_id={conn_id}")
            continue

        # 没超时，表示收到了响应（但可能坏）
        log(f, "INFO", f"recv packet req_id={req_id} size={random.randint(20,120)}B")

        if r < P_TIMEOUT + P_BAD_CHECKSUM:
            log(f, "ERROR", f"bad checksum req_id={req_id} action=drop")
            # 真实系统里，遇到坏包不一定重连；这里选择继续下一轮
            continue

        # 正常成功
        log(f, "INFO", f"request success req_id={req_id} rtt={random.randint(10,80)}ms")

        time.sleep(0.01)

print("generated app.log")

