import telebot
import requests
import time
from flask import Flask
from threading import Thread

# --- CONFIG ---
BOT_TOKEN = '8639547471:AAFTnHv0OBriHxI4ULUMNP5CAUvpYXqhVNs'
CHAT_ID = '-1003839364262'
bot = telebot.TeleBot(BOT_TOKEN)

# Render ko batana padta hai ki hum zinda hain
app = Flask('')
@app.route('/')
def home(): return "SB KING IS ALIVE"

def run_web(): app.run(host='0.0.0.0', port=8080)

def get_prediction():
    try:
        r = requests.get("https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json", timeout=20).json()
        nums = [int(x['number']) for x in r['data']['list'][:3]]
        # Strong Level 1-2 Logic
        last = nums[0]
        if last >= 5: return "SMALL" # Reversal Logic
        else: return "BIG"
    except: return "BIG"

def bot_logic():
    last_issue = ""
    print("🚀 SB KING V80.0 STARTING ON RENDER...")
    while True:
        try:
            r = requests.get("https://draw.ar-lottery01.com/WinGo/WinGo_1M/GetHistoryIssuePage.json", timeout=20).json()
            current_issue = r['data']['list'][0]['issueNumber']
            if current_issue != last_issue:
                pred = get_prediction()
                msg = f"🔱 **SB KING V80.0 (RENDER)**\n\n📅 Period: `{int(current_issue)+1}`\n🎯 Target: **{pred}**\n🔥 Status: **24/7 AUTO**"
                bot.send_message(CHAT_ID, msg, parse_mode="Markdown")
                last_issue = current_issue
            time.sleep(15)
        except: time.sleep(10)

if __name__ == "__main__":
    # Dono kaam saath mein chalenge: Server + Bot
    t = Thread(target=run_web)
    t.start()
    bot_logic()
