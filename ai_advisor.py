# ai_advisor.py
# 调用DeepSeek AI提供配比建议

import requests


def get_ai_advice(cement, water, sand, gravel, calc_result):
    """
    调用DeepSeek AI获取优化建议
    """

    # 请在这里填入你的API Key
    API_KEY = "sk-df5cac1249f74d058f7e4dacae3db544"  # ← 替换成你申请的key

    # 构建提示词
    prompt = f"""你是一位混凝土专家。请根据以下配比数据提供专业建议：

当前配比（每立方米）：
- 水泥：{cement} kg
- 水：{water} kg
- 砂：{sand} kg
- 石子：{gravel} kg

计算结果：
- 水灰比：{calc_result['water_cement_ratio']}
- 砂率：{calc_result['sand_ratio']}%
- 预估强度：C{calc_result['estimated_strength']}

请用简洁的语言（不超过100字）回答：
1. 这个配比的主要问题是什么？
2. 如何优化？
"""

    # 调用DeepSeek API
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 500
    }

    try:
        response = requests.post(
            "https://api.deepseek.com/v1/chat/completions",
            headers=headers,
            json=data,
            timeout=30
        )

        if response.status_code == 200:
            result = response.json()
            return result["choices"][0]["message"]["content"]
        else:
            return f"API调用失败: {response.status_code}"

    except Exception as e:
        return f"连接失败: {str(e)}"


# 测试代码
if __name__ == "__main__":
    from concrete_calc import check_mix_proportion

    # 模拟计算
    calc_result = check_mix_proportion(cement=350, water=175, sand=650, gravel=1150)
    ai_advice = get_ai_advice(350, 175, 650, 1150, calc_result)

    print("AI建议：")
    print(ai_advice)