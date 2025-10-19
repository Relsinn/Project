import requests
import time
from datetime import datetime

# === KONFIGURASI ===
TOKEN = "7998824610:AAEGJ5_NqpnJ46X0hZqiBcRJ2_vxA0U20WI"
CHAT_ID = "1999536233"
USER_ID = 2683820437   

# === FUNGSI KIRIM PESAN TELEGRAM ===
def send_telegram_message(message):
    url = f"https://api.telegram.org/bot7998824610:AAEGJ5_NqpnJ46X0hZqiBcRJ2_vxA0U20WI/sendMessage"
    params = {"chat_id": CHAT_ID, "text": message}
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            print(f"[{waktu_sekarang()}] Pesan terkirim ke Telegram ✅")
        else:
            print(f"[{waktu_sekarang()}] Gagal kirim pesan ❌ ({response.status_code})")
    except Exception as e:
        print(f"[{waktu_sekarang()}] Error kirim Telegram: {e}")

# === FUNGSI CEK STATUS ROBLOX ===
def get_roblox_status(user_id):
    url = "https://presence.roblox.com/v1/presence/users"
    payload = {"userIds": [user_id]}
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            data = response.json()
            status_type = data["userPresences"][0]["userPresenceType"]

            if status_type == 0:
                return "Offline 💤"
            elif status_type == 1:
                return "Online 🌐"
            elif status_type == 2:
                return "Sedang Bermain 🎮"
            elif status_type == 3:
                return "Di Roblox Studio 🧱"
            else:
                return f"Tidak dikenal (kode {status_type})"
        else:
            return f"Gagal mendeteksi status (HTTP {response.status_code})"
    except Exception as e:
        return f"Error koneksi: {e}"

# === FUNGSI WAKTU UNTUK LOG ===
def waktu_sekarang():
    return datetime.now().strftime("%H:%M:%S")

if __name__ == "_main_":
    print("Memulai pemantauan status Roblox...\n")
    last_status = None

    while True:
        status = get_roblox_status(USER_ID)
        print(f"[{waktu_sekarang()}] Status terbaru: {status}")

        if status != last_status and "Error" not in status and "Gagal" not in status:
            message = f"Status pengguna {USER_ID} berubah menjadi: {status}"
            send_telegram_message(message)
            last_status = status

        time.sleep(1)