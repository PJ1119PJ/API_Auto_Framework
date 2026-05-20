import os
import yaml

def load_config():
    """
    读取 config/config.yaml 全局配置文件
    """
    # 获取当前文件的绝对路径，并向上推导定位到项目根目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    config_path = os.path.join(project_root, "config", "config.yaml")
    
    # 读取 YAML 文件内容
    with open(config_path, "r", encoding="utf-8") as f:
        config_data = yaml.safe_load(f)
        
    return config_data

# 直接实例化一个配置字典，方便其他文件直接导入使用
config = load_config()

# 调试用：可以打印看看对不对
if __name__ == "__main__":
    print("当前读取到的全局配置为：", config)