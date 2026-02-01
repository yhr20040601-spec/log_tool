import sys
from collections import Counter  # 1. 引用放头部

def analyze_logs(file_path, top_n):
    # 2. 这里的缩进统一为 4 个空格
    data = Counter()
    
    # 第一遍读取：统计 Top N
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if 'timeout' in line and 'req_id' in line:
                data1 = line.split('req_id=', 1)[1]
                data2 = data1.split(' ', 1)[0].strip()
                data[data2] += 1
    
    # 获取目标 ID 列表
    target_ids = []
    top_list = data.most_common(top_n)
    for item in top_list:
        target_ids.append(item[0])
    
    # 3. 移除了中间的 print(target_ids) 等调试信息，保持输出清爽
    
    groups = {}

    # 第二遍读取：提取详细日志
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            if 'timeout' not in line or 'req_id' not in line:
                continue
            
            id_str = line.split('req_id=', 1)[1]
            id_val = id_str.split(' ', 1)[0].strip()
            
            if id_val in target_ids:
                if id_val not in groups:
                    groups[id_val] = []
                groups[id_val].append(line)

    # 打印结果
    for req_id in groups:
        print(f'--- Trace for req_{req_id} ---')
        for log in groups[req_id]:
            print(log.strip())

# ==========================================
# 程序入口
# ==========================================
if __name__ == '__main__':
    try:
        file_path1 = sys.argv[1]
        # 注意：这里转换前，确保 sys.argv[2] 存在，否则会在 int() 执行前就报 IndexError
        top_N = int(sys.argv[2])
        analyze_logs(file_path1, top_N)

    except IndexError:
        print('❌ 参数错误！')
        print('使用方法：python log_tool.py <文件路径> <TOP数量>')
        print('例子：python log_tool.py data/app.log 5')

    except ValueError:
        print('❌ 错误：TOPN 数量必须是整数')
        print(f'你输入的是：{sys.argv[2]}')

    except FileNotFoundError:
        print(f'❌ 错误：找不到文件 {sys.argv[1]}')
        print('请检查文件路径是否正确')

    except Exception as e:
        print(f'❌ 发生了一个未知错误: {e}')