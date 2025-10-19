import requests
import time

user_id = 2683820437
token = "7998824610:AAEGJ5_NqpnJ46X0hZqiBcRJ2_vxA0U20WI"
chat_id = 1999536233  
delay = 1 

def get_roblox_status(user_id):
    url = "https://presence.roblox.com/v1/presence/users"
    data = {"userIds": [user_id]}
    response = requests.post(url, json=data)
    if response.status_code == 200:
        info = response.json()["userPresences"][0]
        status_type = info["userPresenceType"]
        if status_type == 0:
            return "Offline"
        elif status_type == 1:
            return "Online"
        elif status_type == 2:
            return "Sedang Bermain"
        elif status_type == 3:
            return "Di Roblox Studio"
    return "Gagal mendeteksi status"

def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}
    requests.post(url, data=payload)

last_status = ""
while True:
    status = get_roblox_status(user_id)
    print(f"[LOG] Status sekarang: {status}")
    if status != last_status:
        text = f"Status terbaru pengguna Roblox {user_id}: {status}"
        print(f"[UPDATE] {text}")
        send_telegram_message(text)
        last_status = status
    time.sleep(delay)