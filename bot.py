"""Инлайн-бот: в любом чате наберите @имя_бота и выберите «Кое-что важное»."""
import json, getpass, time, urllib.request

APP_LINK = "https://t.me/ИМЯ_ВАШЕГО_БОТА/heart"   # прямая ссылка на мини-приложение
TOKEN = getpass.getpass("Токен бота (не отображается при вводе): ").strip()

def api(method, **data):
    req = urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{method}",
        json.dumps(data).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=70) as r:
        return json.load(r)["result"]

print("Бот запущен: @" + api("getMe")["username"])
offset = 0
while True:
    try:
        for u in api("getUpdates", offset=offset, timeout=50, allowed_updates=["inline_query"]):
            offset = u["update_id"] + 1
            if "inline_query" in u:
                api("answerInlineQuery", inline_query_id=u["inline_query"]["id"], cache_time=0, results=[{
                    "type": "article", "id": "heart", "title": "Кое-что важное 🤍",
                    "input_message_content": {"message_text": "кое-что важное 🤍"},
                    "reply_markup": {"inline_keyboard": [[{"text": "открыть", "url": APP_LINK}]]}}])
    except KeyboardInterrupt:
        break
    except Exception as error:
        print("Ошибка:", type(error).__name__)
        time.sleep(5)
