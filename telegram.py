import urequests
import config

def send_message(text):
    """
    Sends a message to the configured Telegram chat.
    """
    url = f"https://api.telegram.org/bot{config.TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": config.TELEGRAM_CHAT_ID,
        "text": text
    }
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        print(f"Sending Telegram message: {text}")
        response = urequests.post(url, json=payload, headers=headers)
        # It's important to close response objects in MicroPython to avoid leaking memory/sockets
        response.close()
        return response.status_code == 200
    except Exception as e:
        print(f"Error sending Telegram message: {e}")
        return False
