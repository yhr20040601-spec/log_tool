TARGET_REQ = 27

with open('data/app.log','r',encoding='utf-8',errors='ignore')as f:
    attempt = 0
    timeout_cnt = 0
    failed_cnt = 0
    for lineno, line in enumerate(f,start=1):
        if f'req_id={TARGET_REQ}'in line:
            if 'send packet' in line:
                attempt += 1
                print(f'----attempt {attempt} ----')
            if 'timeout waiting response'in line:
                timeout_cnt += 1
            if 'request failed'in line:
                failed_cnt += 1

            print(lineno,line.strip())
    print(f'summary:timeout={timeout_cnt},failed={failed_cnt}')
