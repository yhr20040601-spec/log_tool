def get_req_id(line):
    parts = line.split()
    for p in parts:
        if p.startswith("req_id="):
            return int(p.split("=", 1)[1])
    return None


def main():
    printed = 0

    with open("data/app.log", "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if "timeout waiting response" in line:
                rid = get_req_id(line)
                if rid is not None:
                    continue
                print(f"timeout req_id={rid}")
                printed += 1
                if printed >= 5:
                    break


if __name__ == "__main__":
    main()