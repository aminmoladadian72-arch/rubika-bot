import os
import json
import random
from flask import Flask, request
import requests

app = Flask(__name__)
TOKEN = "DBFFDA0IBZQOSNPBEQZALTPQGVBTHVFPEPNDIFWJKNXZMGAOEGVPSNHNMUJIQOCK"
RENDER_URL = "https://rubika-bot-o9z6.onrender.com"

def load_links():
    try:
        with open('links.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

@app.route('/', methods=['POST'])
def webhook():
    update = request.get_json()
    try:
        if 'update' in update and update['update'].get('type') == 'NewMessage':
            msg = update['update'].get('new_message', {}).get('message', {})
            text = msg.get('text', '')
            chat_id = msg.get('chat_id', '')
            
            if text and chat_id:
                links = load_links()
                if links:
                    random_link = random.choice(links)
                    url = f"https://botapi.rubika.ir/v3/{TOKEN}/sendMessage"
                    payload = {"chat_id": chat_id, "text": random_link}
                    requests.post(url, json=payload)
    except Exception as e:
        print(f"Error: {e}")
    return "OK", 200

@app.route('/', methods=['GET'])
def health():
    return "Bot is alive!", 200

@app.route('/set_webhook', methods=['GET'])
def set_webhook():
    url = f"https://botapi.rubika.ir/v3/{TOKEN}/setWebhook"
    payload = {"endpoint": RENDER_URL}
    try:
        res = requests.post(url, json=payload)
        return f"Webhook Setup Response: {res.text}", 200
    except Exception as e:
        return f"Error setting webhook: {e}", 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))
