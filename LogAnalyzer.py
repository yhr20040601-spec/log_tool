import sys
from collections import Counter
class LogAnalyzer:
   def __init__(self,top_n,file_path):
      self.file_path = file_path
      self.top_n = top_n
   def get_top_n_ids(self):
      
      data = Counter()
      with open(self.file_path,'r',encoding='utf-8',errors='ignore')as f:
         for line in f:
            if 'timeout' in line and 'req_id' in line:
               data1 = line.split('req_id=',1)[1]
               data2 = data1.split(' ',1)[0].strip()
               data[data2] += 1

         top_id = data.most_common(self.top_n)
         top_ids = []
         for ids in top_id:
            top_ids.append(ids[0])
         return top_ids
   def iter_logs(self,target_ids):
     
      with open(self.file_path,'r',encoding='utf-8',errors='ignore')as f:
         for line in f:
            if 'timeout' not in line or 'req_id' not in line:
               continue
            id = line.split('req_id=',1)[1]
            id1 = id.split(' ',1)[0].strip()
            if id1 in target_ids:
               yield line
        
   
if __name__ == '__main__':
   import sys
   file_path = sys.argv[1]
   n = int(sys.argv[2])
   tool = LogAnalyzer(n,file_path)
   target_ids = tool.get_top_n_ids()
   print(f'正在分析 Top {n} 的详细日志')
   for log in tool.iter_logs(target_ids):
      print(log.strip())
      
      
        