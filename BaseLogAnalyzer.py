import sys
from collections import Counter
#平行宇宙的注释，主宇宙看不见
# ================================
# 1. 架构师设计的图纸 (父类)
# ================================
class BaseLogAnalyzer:
    def __init__(self, top_n, file_path):
        self.file_path = file_path
        self.top_n = top_n

    # 留给子类的作业
    def parse_id(self, line):
        return None

    def get_top_n_ids(self):
        data = Counter()
        with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                # 遇到具体逻辑，找子类帮忙
                extracted_id = self.parse_id(line)
                if extracted_id is not None:
                    data[extracted_id] += 1
        
        # 提取前 N 名
        return [item[0] for item in data.most_common(self.top_n)]

    def iter_logs(self, target_ids):
        with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                extracted_id = self.parse_id(line)
                if extracted_id is not None and extracted_id in target_ids:
                    yield line

# ================================
# 2. 华为基站 (处理标准日志)
# ================================
class AppLogAnalyzer(BaseLogAnalyzer):
    def parse_id(self, line):
        if 'timeout' not in line or 'req_id' not in line:
            return None
        try:
            # 逻辑：req_id=1001 
            part1 = line.split('req_id=', 1)[1]
            return part1.split(' ', 1)[0].strip()
        except:
            return None

# ================================
# 3. 爱立信基站 (处理 CSV 日志)
# ================================
class CsvLogAnalyzer(BaseLogAnalyzer):
    def parse_id(self, line):
        # 简单的 CSV 保护
        if ',' not in line: 
            return None
        try:
            # 逻辑：time,id,msg -> 取中间的
            parts = line.split(',')
            if len(parts) >= 2:
                return parts[1].strip()
            return None
        except:
            return None

# ================================
# 4. 启动控制台
# ================================
if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('❌ 用法: python log_tool.py <文件路径> <N>')
        sys.exit()
        
    file_path = sys.argv[1]
    n = int(sys.argv[2])
    
    print(f"🚀 开始分析文件: {file_path}")

    # 智能选择分析器
    if file_path.endswith('.csv'):
        tool = CsvLogAnalyzer(n, file_path)
    else:
        tool = AppLogAnalyzer(n, file_path)

    # 统一执行
    try:
        target_ids = tool.get_top_n_ids()
        print(f'📊 Top {n} 异常 ID: {target_ids}')
        print('-' * 30)

        for log in tool.iter_logs(target_ids):
            print(log.strip())
            
    except FileNotFoundError:
        print("❌ 错误：找不到文件，请检查路径！")
    except Exception as e:
        print(f"❌ 发生未知错误: {e}")