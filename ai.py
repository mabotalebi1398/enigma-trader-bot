import base64
import json
import re
from openai import OpenAI
from api import get_api_key
import prompt  # ماژول پرامپت شما

def get_client():
    """ساخت هوشمند کلاینت فقط در صورت وجود کلید API"""
    api_key = get_api_key()
    if not api_key:
        return None
    return OpenAI(
        base_url='https://api.gapgpt.app/v1', 
        api_key=api_key
    )

def encode_image(image_path):
    """تبدیل عکس به فرمت Base64"""
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode("utf-8")

def safe_parse_json(text: str):
    """استخراج و اعتبارسنجی JSON از خروجی مدل"""
    try:
        return json.loads(text)
    except Exception:
        m = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if m:
            return json.loads(m.group(0))
        raise ValueError("خروجی مدل یک JSON معتبر نیست!")

def analyze_charts(lower_path, medium_path, higher_path, custom_prompt=None):
    """
    تابع اصلی تحلیل چارت که مسیر ۳ تصویر مربوط به تایم‌فریم‌ها را دریافت می‌کند
    """
    client = get_client()
    if not client:
        raise ValueError("کلید API یافت نشد! لطفاً ابتدا کلید را در برنامه وارد کنید.")

    # کدگذاری تصاویر
    lower_image = encode_image(lower_path)
    medium_image = encode_image(medium_path)
    higher_image = encode_image(higher_path)

    # انتخاب پرامپت ارسال
    sending_prompt = custom_prompt if custom_prompt else prompt.ai_prompt2.strip()

    # ارسال درخواست به API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},  # خروجی اجباری JSON
        temperature=0.1,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": sending_prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{higher_image}"}},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{medium_image}"}},
                    {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{lower_image}"}},
                ],
            }
        ],
    )

    content = response.choices[0].message.content
    return safe_parse_json(content)