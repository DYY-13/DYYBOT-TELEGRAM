import os
import telebot
import google.generativeai as genai

# Sistem otomatis mengambil kunci rahasia dari server hosting
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN')
GEMINI_KEY = os.environ.get('GEMINI_KEY')

# Mengaktifkan Bot Telegram dan AI Gemini
bot = telebot.TeleBot(TELEGRAM_TOKEN)
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-1.5-flash') # Menggunakan versi Flash agar cepat dan gratis

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Halo! Aku AI Bot buatanmu yang aktif 24 jam. Silakan tanya apa saja!")

@bot.message_handler(func=lambda message: True)
def reply_with_ai(message):
    try:
        # Mengirim teks dari Telegram ke AI Google Gemini
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "ahh uhh ahh uhh maaf tunggu dulu ya!")

if __name__ == "__main__":
    print("Bot kamu sedang berjalan...")
    bot.infinity_polling()
