import requests, time, os
from bs4 import BeautifulSoup

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID   = os.environ["CHAT_ID"]
URL       = "https://kluser.devcem.com"
INTERVAL  = 5  # seconds between each check

def send_telegram(msg):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": msg},
        timeout=10
    )

def get_status():
    r = requests.get(URL, timeout=15)
    soup = BeautifulSoup(r.text, "html.parser")
    # Try to find the status text on the page
    text = soup.get_text(" ", strip=True).upper()
    if " ON " in text or text.startswith("ON"):
        return "generator_on"
    elif "-" in text and "OFF" not in text:
        return "edl_on"
    else:
        return "all_off"

def status_message(s):
    if s == "generator_on":
        return "🔌 Generator is now ON — EDL is OFF"
    elif s == "edl_on":
        return "⚡ EDL (government) electricity is now ON"
    else:
        return "🌙 All electricity is OFF"

last = None
send_telegram("✅ Monitor started. Checking every 5 seconds.")

while True:
    try:
        current = get_status()
        if current != last:
            send_telegram(status_message(current))
            last = current
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(INTERVAL)