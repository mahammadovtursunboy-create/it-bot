import telebot
from telebot import types

TOKEN = "8257738314:AAFQZgvf8gY2nelk_3I_Abq6GZxUPwnVTgI"
bot = telebot.TeleBot(TOKEN)

# 📢 Majburiy kanallar
CHANNELS = [
    "@Tursunboy_498",
    "@Tursunboy_2o_o8_1"
]


def check_subscription(user_id):
    """
    Foydalanuvchi barcha kanallarga obuna bo‘lganini tekshiradi
    """
    for channel in CHANNELS:
        try:
            status = bot.get_chat_member(channel, user_id).status
            if status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    return True


# 🔘 Asosiy menu
def main_menu():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add("💻 IT yo‘nalishlari haqida ma'lumot")
    keyboard.add("🎥 IT video darsliklari")
    keyboard.add("🧠 IT Test o‘yinlari")
    keyboard.add("ℹ️ Bot haqida")
    return keyboard


@bot.message_handler(commands=['start'])
def start_handler(message):
    user_id = message.from_user.id

    # Agar obuna bo‘lmagan bo‘lsa
    if not check_subscription(user_id):
        keyboard = types.InlineKeyboardMarkup(row_width=1)

        for channel in CHANNELS:
            keyboard.add(
                types.InlineKeyboardButton(
                    text=f"➕ {channel}",
                    url=f"https://t.me/{channel.replace('@','')}"
                )
            )

        keyboard.add(
            types.InlineKeyboardButton(
                text="✅ Tekshirish",
                callback_data="check_sub"
            )
        )

        bot.send_message(
            message.chat.id,
            "🚫 Botdan foydalanish uchun quyidagi kanallarga obuna bo‘ling:",
            reply_markup=keyboard
        )
        return

    # Agar obuna bo‘lsa
    bot.send_message(
        message.chat.id,
        "✅ Rahmat! Siz barcha kanallarga obuna bo‘ldingiz.\nQuyidagi bo‘limlardan birini tanlang 👇",
        reply_markup=main_menu()
    )


@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_sub_callback(call):
    user_id = call.from_user.id

    if check_subscription(user_id):
        bot.edit_message_text(
            "✅ Obuna tasdiqlandi!\nQuyidagi bo‘limlardan birini tanlang 👇",
            call.message.chat.id,
            call.message.message_id
        )

        bot.send_message(
            call.message.chat.id,
            "📋 Asosiy menu:",
            reply_markup=main_menu()
        )
    else:
        bot.answer_callback_query(
            call.id,
            "❌ Hali ham barcha kanallarga obuna emassiz!",
            show_alert=True
        )


# 💻 IT yo‘nalishlari
@bot.message_handler(func=lambda m: m.text == "💻 IT yo‘nalishlari haqida ma'lumot")
def it_info(message):
    reply = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Frontend")
    btn2 = types.KeyboardButton("Backend")
    btn3 = types.KeyboardButton("Mobile Development")
    btn4 = types.KeyboardButton("Data Science")
    btn5 = types.KeyboardButton("Cyber Security")
    btn6 = types.KeyboardButton("AI & Machine Learning")
    reply.add(btn1, btn2, btn3, btn4, btn5, btn6)    
    bot.send_message(
        message.chat.id,
        "💻 IT yo‘nalishlari:\n\n"
        "🔹 Frontend\n"
        "🔹 Backend\n"
        "🔹 Mobile Development\n"
        "🔹 Data Science\n"
        "🔹 Cyber Security\n"
        "🔹 AI & Machine Learning",
        reply_markup=reply
    )
@bot.message_handler(func=lambda message : True)
def replys(message):
    if message.text == "Frontend":
        bot.send_message(message.chat.id, "💻 Frontend — bu foydalanuvchi ko‘radigan va ishlatadigan sayt yoki ilovaning tashqi qismi.\n"
"Ya’ni tugmalar, ranglar, menyular, formalar va sahifadagi barcha ko‘rinadigan elementlar frontendga kiradi.\n\n"
"Asosiy texnologiyalar:\n"
"HTML — sahifa tuzilishi\n"
"CSS — dizayn va bezak\n"
"JavaScript — harakat va interaktivlik\n\n"
"Frontend dasturchi vazifasi:\n"
"Dizaynni kodga aylantirish\n"
"Saytni telefon va kompyuterga mos qilish\n"
"Foydalanuvchi uchun qulay interfeys yaratish\n\n"
"Qayerda ishlatiladi?\n"
"Web saytlar\n"
"Web ilovalar\n"
"Online platformalar"
)
    elif message.text == "Backend":
        bot.send_message(message.chat.id, "🖥️ Backend — bu sayt yoki ilovaning foydalanuvchi ko‘rmaydigan, ammo ishlashini ta’minlaydigan qismi.\n"
"Ya’ni ma’lumotlar bazasi bilan ishlash, serverdagi logika, foydalanuvchi so‘rovlarini qayta ishlash backendga kiradi.\n\n"
"Asosiy texnologiyalar:\n"
"Python (Django, Flask)\n"
"PHP (Laravel, Symfony)\n"
"Node.js\n"
"Java, C#\n\n"
"Backend dasturchi vazifasi:\n"
"Ma’lumotlarni saqlash va boshqarish\n"
"Server logikasini yaratish\n"
"API orqali frontend bilan bog‘lash\n\n"
"Qayerda ishlatiladi?\n"
"Web saytlar\n"
"Mobil ilovalar\n"
"Onlayn platformalar va xizmatlar"
)
    elif message.text == "Mobile Development":
        bot.send_message(message.chat.id, "📱 Mobile Development — bu mobil ilovalarni yaratish va ishlashini ta’minlash bilan shug‘ullanuvchi soha.\n"
"Ya’ni foydalanuvchi telefonida ishlaydigan ilovalar, o‘yinlar va servislar mobile development orqali yaratiladi.\n\n"
"Asosiy texnologiyalar:\n"
"Android — Java, Kotlin\n"
"iOS — Swift, Objective-C\n"
"Cross-platform — Flutter, React Native, Xamarin\n\n"
"Mobile dasturchi vazifasi:\n"
"Mobil ilovalarni yaratish va test qilish\n"
"Foydalanuvchi interfeysini qulay qilish\n"
"Frontend va backend bilan integratsiya qilish\n\n"
"Qayerda ishlatiladi?\n"
"Android va iOS ilovalar\n"
"Mobil o‘yinlar\n"
"Onlayn xizmatlar va platformalar"
)
    elif message.text == "Data Science":
        bot.send_message(message.chat.id, "📊 Data Science — bu katta hajmdagi ma’lumotlarni tahlil qilish, ulardan foydali natijalar chiqarish va qaror qabul qilish uchun ishlatiladigan soha.\n"
"Ya’ni ma’lumotlarni yig‘ish, tozalash, tahlil qilish va vizualizatsiya qilish Data Sciencega kiradi.\n\n"
"Asosiy texnologiyalar:\n"
"Python (Pandas, NumPy, Matplotlib, Scikit-learn)\n"
"R\n"
"SQL\n"
"Machine Learning va AI kutubxonalari\n\n"
"Data Scientist vazifasi:\n"
"Ma’lumotlarni yig‘ish va tozalash\n"
"Statistik tahlil va modellash\n"
"Natijalarni vizualizatsiya qilish\n"
"Biznes qarorlarini qo‘llab-quvvatlash\n\n"
"Qayerda ishlatiladi?\n"
"Bank va moliya sektorida\n"
"Marketing va reklama tahlilida\n"
"Sog‘liqni saqlash va ilmiy tadqiqotlarda\n"
"Onlayn platformalar va texnologiya kompaniyalarida"
)
    elif message.text =="Cyber Security":
        bot.send_message(message.chat.id, "🛡️ Cyber Security — bu kompyuter tizimlari, tarmoqlar va ma’lumotlarni xavfsizligini ta’minlash sohasidir.\n"
"Ya’ni xakerlik hujumlaridan himoyalanish, ma’lumotlarni shifrlash va tizimlarni tekshirish Cyber Securityga kiradi.\n\n"
"Asosiy texnologiyalar va vositalar:\n"
"Firewalls, VPN, IDS/IPS\n"
"Penetration testing (Pentest)\n"
"Antivirus va shifrlash vositalari\n"
"Python, Bash, Linux Security Tools\n\n"
"Cyber Security mutaxassisi vazifasi:\n"
"Tizimlarni himoya qilish\n"
"Xavfsizlik auditlari o'tkazish\n"
"Xavfli hujumlarni aniqlash va bartaraf etish\n"
"Foydalanuvchi ma’lumotlarini himoya qilish\n\n"
"Qayerda ishlatiladi?\n"
"Bank va moliya tizimlarida\n"
"Korporativ IT infratuzilmalarda\n"
"Onlayn platformalar va web xizmatlarda\n"
"Hukumat va xavfsizlik organlarida"
)
    elif message.text =="AI & Machine Learning":
        bot.send_message(message.chat.id, "🤖 AI & Machine Learning — bu mashina va dasturlarni inson kabi o‘rganish, qaror qabul qilish va tahlil qilishga o‘rgatadigan soha.\n"
"Ya’ni mashina o‘rganishi, sun’iy intellekt algoritmlari, bashorat qilish va avtomatlashtirish AI & ML ga kiradi.\n\n"
"Asosiy texnologiyalar:\n"
"Python (TensorFlow, PyTorch, Scikit-learn)\n"
"R, MATLAB\n"
"Data Science kutubxonalari\n"
"Neural Networks va Deep Learning\n\n"
"AI & ML mutaxassisi vazifasi:\n"
"Ma’lumotlarni tahlil qilish\n"
"Mashina o‘rganish modellarini yaratish\n"
"Predictive analytics va avtomatlashtirish\n"
"Sun’iy intellektni amaliyotga tatbiq qilish\n\n"
"Qayerda ishlatiladi?\n"
"Online platformalar va e-commerce\n"
"Sog‘liqni saqlash va ilmiy tadqiqotlar\n"
"Marketing va reklama tahlili\n"
"Avtomatlashtirilgan tizimlar va IoT"
)



# 🎥 IT video darsliklari
@bot.message_handler(func=lambda m: m.text == "🎥 IT video darsliklari")
def it_videos(message):
    bot.send_message(
        message.chat.id,
        "🎥 IT video darsliklari:\n\n"
        "▶️ Python\n"
        "▶️ Web dasturlash\n"
        "▶️ Telegram bot\n\n"
        "📌 Video darslar tez orada qo‘shiladi"
    )


# 🧠 IT Test o‘yinlari
@bot.message_handler(func=lambda m: m.text == "🧠 IT Test o‘yinlari")
def it_tests(message):
    bot.send_message(
        message.chat.id,
        "🧠 IT test o‘yinlari hozircha ishlab chiqilmoqda 🚧"
    )


# ℹ️ Bot haqida
@bot.message_handler(func=lambda m: m.text == "ℹ️ Bot haqida")
def about_bot(message):
    bot.send_message(
        message.chat.id,
        "ℹ️ Bot haqida:\n\n"
        "🤖 Ushbu bot IT sohasini o‘rganishga yordam beradi.\n"
        "🚀 Maqsad — yoshlarni ITga qiziqtirish."
    )


if __name__ == "__main__":
    print("🤖 Bot ishga tushdi...")
    bot.infinity_polling(skip_pending=True)
