import pytest
import json
import os
from utils.request_client import client

# 自动定位并读取我们刚刚写好的 JSON 测试数据集
DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "login_data.json")
with open(DATA_PATH, "r", encoding="utf-8") as f:
    test_cases = json.load(f)

class TestPostDataDriven:

    # 核心绝招：使用 pytest 参数化驱动，把 json 数据集里的 3 组数据自动变成 3 个独立的测试用例！
    @pytest.mark.parametrize("case", test_cases, ids=[c["scene"] for c in test_cases])
    def test_create_post_by_data(self, case):
        """数据驱动测试：多场景自动化轰炸"""
        
        # 1. 从数据集中动态提取入参
        payload = {
            "title": case["title"],
            "body": case["body"],
            "userId": case["userId"]
        }
        
        print(f"\n🎬 正在执行场景: 【{case['scene']}】")
        
        # 2. 发动请求
        response = client.request("POST", "/posts", json=payload)
        
        # 3. 动态断言：每个场景预期的状态码可能不同
        assert response.status_code == case["expected_code"]
        
        res_json = response.json()
        assert "id" in res_json
        print(f"✅ 场景 【{case['scene']}】 校验通过，返回 ID: {res_json['id']}")