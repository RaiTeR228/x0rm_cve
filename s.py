from netaddr import *

start_ip = IPAddress('147.185.221.0')
end_ip = IPAddress('147.185.221.255')
cidrs = cidr_merge([IPRange(start_ip, end_ip)])

for cidr in cidrs:
    print(cidr)


# import requests

# TOKEN = "7327749131:AAF3-fsV1Owfu_RxG04w6pcukVq-yxvSCEw"
# CHAT_ID = "1194992232"

# def send_telegram_message(text):
#     url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
#     params = {
#         "chat_id": CHAT_ID,
#         "text": text
#     }
#     response = requests.post(url, params=params)
#     return response.json()

# # Пример использования
# send_telegram_message("Привет через Bot API!")