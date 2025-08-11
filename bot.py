import requests
from config import HEADERS, TRADING_BASE

def check_connection():
    account = requests.get(f"{TRADING_BASE}/v2/account", headers=HEADERS)
    clock   = requests.get(f"{TRADING_BASE}/v2/clock", headers=HEADERS)
    print("Account status code:", account.status_code)
    print("Clock status code:", clock.status_code)
    if account.ok and clock.ok:
        print("✅ Keys OK, connected to Alpaca Paper Trading API.")
    else:
        print("❌ Connection failed:", account.text, clock.text)

if __name__ == "__main__":
    check_connection()
