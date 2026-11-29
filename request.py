import requests
import getpass

# 1. 基础配置（以 DeepSeek 为例，替换为你自己的 API Key）
api_key = getpass.getpass(prompt="请输入你的 API Key: ", echo_char="*")
api_url = "https://api.llm.ustc.edu.cn/v1/chat/completions"

headers = {"Content-Type": "application/json"}
headers = {f"Authorization": "Bearer {api_key}"}

# 2. 构造请求体，让它帮你写自我介绍
data = {"model": "qwen-chat", "messages": [{"role": "user", "content": "帮我写一段100字的自我介绍，突出我的技术背景"}]}

# 3. 发送请求并提取结果
response = requests.post(api_url, headers=headers, json=data)
print(response.json()["choices"][0]["message"]["content"])
