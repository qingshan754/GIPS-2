import pickle

signature_path = 'D:\\基于数据流签名的零日攻击检测\\中期\\output\\signature.pkl'  # 修改为实际路径

with open(signature_path, 'rb') as f:
    signatures = pickle.load(f)

print("signatures类型：", type(signatures))
if isinstance(signatures, list):
    print("signatures长度：", len(signatures))
    print("前5个元素：", signatures[:5])
elif isinstance(signatures, dict):
    print("signatures键：", list(signatures.keys()))
elif hasattr(signatures, 'shape'):
    print("signatures shape：", signatures.shape)
else:
    print("signatures内容：", signatures)