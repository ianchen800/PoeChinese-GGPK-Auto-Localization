import os
import json
import subprocess
import sys

CONFIG_FILE = "config.json"

def load_config():
    default_config = {
        "target_path": r"D:\Program Files (x86)\Grinding Gear Games\Path of Exile\Content.ggpk",
        "tool_path": r"C:\Users\Ian Chen\Desktop\PoeChinese3_win-x64.exe"
    }
    
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=4)
        return default_config
    
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def run_localization():
    config = load_config()
    target = config.get("target_path")
    tool = config.get("tool_path")

    # check if file exist
    if not os.path.exists(tool):
        print(f"error: can't find {tool}")
        return

    if not os.path.exists(target):
        print(f"error can't find {target}")
        return

    try:
        # 使用 subprocess 呼叫外部程式並傳遞參數
        subprocess.run([tool, target], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Failed {e}")
    except Exception as e:
        print(f"unexpected error] {e}")

if __name__ == "__main__":
    run_localization()
