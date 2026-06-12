import requests

# رابط تشغيل نموذج HiDream-E1-Full المتعدد المهام
API_URL = "https://api-inference.huggingface.co/models/HiDream-ai/HiDream-E1-Full"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def query_hidream(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("برنامج تشغيل HiDream-E1-Full جاهز!")
