import pickle

# 请将路径替换为你 config.ini 中设置的实际路径
payload_file = 'D:\基于数据流签名的零日攻击检测\中期\output\payload.pkl'
label_file = 'D:\基于数据流签名的零日攻击检测\中期\output\label.pkl'

# 读取 Payload
with open(payload_file, 'rb') as f:
    payloads = pickle.load(f)

# 读取 Label
with open(label_file, 'rb') as f:
    labels = pickle.load(f)

# 打印前 5 条进行查看
print(f"总数据量: {len(payloads)}")
print("-" * 30)

for i in range(min(5, len(payloads))):
    print(f"数据索引 [{i}]")
    print(f"标签 (Label): {labels[i]}")
    print(f"载荷 (Payload): {payloads[i][:100]}...") # 仅展示前100字符
    print("-" * 15)