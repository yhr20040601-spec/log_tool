import sys
class BaseLogAnalyzer:
    def __init__(self,top_n,file_path):
        self.file_path = file_path
        self.top_n = top_n

    def parse_id(self,line):
        return None
    
    def get_top_n_ids(self):
        from collections import Counter
        data = Counter()
        with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                extracted_id = self.parse_id(line)
                if extracted_id is not None:
                    data[extracted_id] += 1
        top_list = data.most_common(self.top_n)
        top_ids = []
        for item in top_list:
            top_ids.append(item[0])
        return top_ids      
    def iter_logs(self,target_ids):
        with open(self.file_path,'r',encoding='utf-8',errors='ignore')as f:
            for line in f:
                extracted_id = self.parse_id(line)       
                if extracted_id is not None and extracted_id in target_ids:
                    yield line  

class AppLogAnalyzer(BaseLogAnalyzer):

    def parse_id(self,line):
        if 'timeout' not in line or 'req_id' not in line:
            return None
        try:
          data = line.split('req_id=',1)[1]
          data1 = data.split(' ',1)[0].strip()
          return data1  
        except:
            return None

if __name__ == '__main__':
    if len(sys.argv)< 3:
        print('请提供文件路径和N')
        sys.exit()
    file_path = sys.argv[1]
    n = int(sys.argv[2])

    tool = AppLogAnalyzer(n,file_path)

    target_ids = tool.get_top_n_ids()
    print(f'Top{n} IDs:{target_ids}')

    for log in tool.iter_logs(target_ids):
        print(log.strip())
    