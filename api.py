import json
import os

CONFIG_FILE = "config.json"

def get_api_key():
    """خواندن API Key از فایل json"""
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get("api_key", "").strip()
        except Exception:
            return ""
    return ""

def save_api_key(api_key):
    """ذخیره API Key در فایل json"""
    try:
        data = {"api_key": api_key.strip()}
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"خطا در ذخیره‌سازی API Key: {e}")
        return False

# متغیری که فایل ai.py به دنبال آن می‌گردد
api_key = get_api_key()