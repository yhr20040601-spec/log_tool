from collections import Counter

LOG_FILE = 'app.log'
send = 100
timeout = 22
rate = timeout / send
print('send =',send,'timeout =',timeout)
print(f'timeout_rate = {timeout}/{send} = {timeout/send:.2%}') 


