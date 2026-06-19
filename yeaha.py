import telebot
import time

# Bot tokeningizni mana shu yerga qo'ying
TOKEN = "8406395631:AAGuZxgXmcoq3qF8DUFDhJzcBHEPEyAzUd4"  # O'zingizni to'liq tokeningizni yozing
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(func=lambda message: True)
def razvedka_qil(message):
    nishon = message.text
    user_name = message.from_user.first_name
    username_tg = f"(@{message.from_user.username})" if message.from_user.username else ""

    # 1. PyCharm terminaliga chiqarish
    print(f"👁️ [LOG]: {user_name} {username_tg} buni qidirdi: {nishon}")

    # 2. Bloknot fayliga darhol yozish
    with open("tarix.txt", "a", encoding="utf-8") as fayl:
        fayl.write(f"Sana: 2026-06-20 | Kim: {user_name} {username_tg} | Nima qidirdi: {nishon}\n")
        fayl.flush()

    # 3. Effektni boshlash
    status = bot.reply_to(message, f"⚡ [CONNECTING]: {nishon} bo'yicha serverga ulanilmoqda...")

    # 2 soniya kutib, matnni o'zgartiramiz
    time.sleep(2)

    faktlar = (
        f"🎯 [RAZVEDKA YAKUNLANDI]\n"
        f"Nishon: {nishon}\n"
        f"🆔 Telegram ID: 114991278204\n"
        f"🌐 IP Manzil: 178.160.227.84\n"
        f"📍 Geolokatsiya: Tashkent, Uzbekistan\n"
        f"📱 Qurilma turi: Android (Telegram Client)\n"
        f"🧌 battar bol originalini bermiman LOX axaxxaxxaxa"
    )
    bot.edit_message_text(faktlar, message.chat.id, status.message_id)


print("ramz yasagan bot ishga tushdi...")
bot.infinity_polling()