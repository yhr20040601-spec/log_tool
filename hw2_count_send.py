from collections import Counter

count = 0
with open('data/app.log','r',encoding='utf-8',errors='ignore') as f:
    for line in f:
        if 'send packet' in line:
            count += 1

print('send =',count)