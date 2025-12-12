import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = telebot.TeleBot(TOKEN)

user_data = {}

@bot.message_handler(commands=['start', 'Check'])
def start(message):
    bot.send_message(message.chat.id, "Merhaba! Lütfen Ad-Soyad yazın:")
    user_data[message.chat.id] = {"step": 1}

@bot.message_handler(func=lambda m: True)
def handle(message):
    cid = message.chat.id

    if cid not in user_data:
        return
    
    step = user_data[cid]["step"]

    if step == 1:
        user_data[cid]["adsoyad"] = message.text
        bot.send_message(cid, "Tarih nedir? (ör: 14 Ocak)")
        user_data[cid]["step"] = 2

    elif step == 2:
        user_data[cid]["tarih"] = message.text
        bot.send_message(cid, "Özel Number’ı girin:")
        user_data[cid]["step"] = 3

    elif step == 3:
        user_data[cid]["number"] = message.text
        bot.send_message(cid, "CV Number’ı girin:")
        user_data[cid]["step"] = 4

    elif step == 4:
        user_data[cid]["cv"] = message.text

        adsoyad = user_data[cid]["adsoyad"]
        tarih = user_data[cid]["tarih"]
        number = user_data[cid]["number"]
        cv = user_data[cid]["cv"]

        text = (
            "📌 *Yeni Check Formu*\n\n"
            f"👤 *Ad-Soyad:* {adsoyad}\n"
            f"📅 *Tarih:* {tarih}\n"
            f"🔐 *Number:* {number}\n"
            f"🔑 *CV Number:* {cv}"
        )

        bot.send_message(ADMIN_ID, text, parse_mode="Markdown")
        bot.send_message(cid, "✔ Bilgileriniz başarıyla gönderildi!")

        del user_data[cid]

bot.polling()
