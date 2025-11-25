import pickle
from core.GIPS import MV2

# 修改为你的payload文件路径
payload_path = 'D:\\基于数据流签名的零日攻击检测\\中期\\output\\payload.pkl'

with open(payload_path, 'rb') as f:
    payloads = pickle.load(f)

# 这里参数用示例值，按你的实际情况调整
window_size = 10
K = 5
M = 3

result = MV2(payloads, window_size, K, M)

print("MV2返回值类型：", type(result))
print("MV2返回值长度：", len(result))
print("第一个元素类型：", type(result[0]))
print("第一个元素内容：", result[0])

# 如果需要详细结构
for i, item in enumerate(result[:5]):
    print(f"第{i+1}个元素：{item}")