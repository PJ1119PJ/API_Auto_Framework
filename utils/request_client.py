import requests
from utils.config_loader import config

class RequestClient:
    def __init__(self):
        # 从刚刚打通的配置里拿到大本营域名和超时时间
        self.base_url = config.get("base_url")
        self.timeout = config.get("timeout", 5)
        # 初始化一个 Session，它能帮我们在同一个链条里自动保持一些状态
        self.session = requests.Session()

    def request(self, method, url, **kwargs):
        """
        统一请求核心方法
        """
        full_url = f"{self.base_url}{url}"
        
        if "timeout" not in kwargs:
            kwargs["timeout"] = self.timeout

        # 强制清空代理，绕过本地梯子
        self.session.proxies = {"http": None, "https": None}

        print(f"\n================ 🚀 发送请求 ================")
        print(f"【方法】: {method.upper()}")
        print(f"【地址】: {full_url}")
        if "json" in kwargs:
            print(f"【入参】: {kwargs['json']}")

        try:
            response = self.session.request(method, full_url, **kwargs)
            
            print(f"================ 📥 收到响应 ================")
            print(f"【状态码】: {response.status_code}")
            print(f"【返回体】: {response.text}")
            print(f"============================================\n")
            
            return response
        except Exception as e:
            print(f"❌ 请求发生异常: {e}")
            raise e

# 直接实例化，方便后面所有的测试用例当成“公共长枪”来用
client = RequestClient()