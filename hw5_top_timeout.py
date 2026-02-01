from collections import Counter
def get_req_id(line):
    parts=line.split()
    for p in parts:
        if p.startswith('req_id='):
            return int(p.split('=',1)[1])
    return None

timeout_by_req = Counter()

with open('data/app.log','r',encoding='utf-8',errors='ignore') as f:
    for line in f:
        if 'timeout waiting response'in line:
            rid = get_req_id(line)
            debug = 0
            print('DBG rid=',rid,'LINE=',line.strip())
            debug +=1
            if debug > 3:
                break
            if rid is None:
                continue
            timeout_by_req [rid]+= 1
print(f'top_timeout={timeout_by_req.most_common(5)}')

            
