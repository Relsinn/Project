import requests

token = "7998824610:AAEGJ5_NqpnJ46X0hZqiBcRJ2_vxA0U20WI"
chat_id = "1999536233"
message = "terhubung"

url = f"https://api.telegram.org/bot7998824610:AAEGJ5_NqpnJ46X0hZqiBcRJ2_vxA0U20WI/sendMessage"
params = {"chat_id": chat_id, "text" : message}

response = requests.get(url, params=params)

if response.status_code == 200:
    print("pesan berhasil terkirim")
else:
    print("gagal kirim pesan")
    print(response.text)