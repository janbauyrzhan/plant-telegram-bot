import telebot
import os
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

# Дәрілік өсімдіктер дерегі
plants_data = {
    "Алоэ": {
        "info": "Алоэ – қабынуға қарсы, жара жазуды жылдамдатып, тері ауруларына пайдалы өсімдік.",
        "usage": "Жапырағын ашып, ішкі желімін жараға немесе бет терісіне жағып пайдаланыңыз."
    },
    "Шалфей": {
        "info": "Шалфей – тамақ аурулары мен тыныс жолдарының қабынуына қарсы, антисептик қасиеті бар.",
        "usage": "1 ас қасық кептірілген шалфейді 200 мл қайнаған суға құйып, 15 мин тұндырып, шай ретінде ішіңіз."
    },
    "Ромашка": {
        "info": "Ромашка – тыныштандырады, асқорытуға және теріге пайдалы, қабынуға қарсы.",
        "usage": "1-2 шай қасық ромашка гүлін 1 шыныаяқ ыстық суға салып, 10 мин тұндырып, шай ретінде ішу немесе бетке компресс жасау."
    },
    "Зімбір": {
        "info": "Зімбір – жүрек айнуын, ас қорыту бұзылыстарын және суық тиюді емдеуге көмектеседі.",
        "usage": "Туралған зімбір түбірін шайға, ас қасық балмен қосып ішу немесе тамаққа дәмдеуіш ретінде қолдану."
    },
    "Жалбыз": {
        "info": "Жалбыз – жүйке жүйесін тыныштандырып, ас қорытуға жақсы әсер етеді.",
        "usage": "Жаңа немесе кептірілген жалбыз жапырағын шайға салып, 10 мин тұндырып ішу."
    }
}

# /start және /help командасы
@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton("Өсімдік туралы ақпарат"))
    bot.send_message(
        message.chat.id,
        "Сәлем! Мен – дәрілік өсімдіктер туралы ботпын.\n\n«Бұл бот дәрілік өсімдіктер жайында ақпарат береді"
        "Мұнда жеңіл ауруларға арналған ақпараттар және оларды қалай қолдану керек екенін біле аласыз",
        reply_markup=markup
    )

# /info командасы
@bot.message_handler(commands=['info'])
def send_bot_info(message):
    bot.send_message(message.chat.id, "Бұл бот дәстүрлі дәрілік өсімдіктер туралы қысқаша ақпарат береді. 🌿")

# /plants командасы – өсімдік тізімі
@bot.message_handler(commands=['plants'])
def send_plant_list(message):
    plant_list = "\n".join(plants_data.keys())
    bot.send_message(message.chat.id, f"🌱 Дәрілік өсімдіктер тізімі:\n{plant_list}")

# /find командасы – іздеу нұсқаулығы
@bot.message_handler(commands=['find'])
def find_instruction(message):
    bot.send_message(message.chat.id, "Өсімдіктің атауын жазыңыз немесе тізімнен таңдаңыз.")

# /advice командасы – жалпы кеңестер
@bot.message_handler(commands=['advice'])
def general_advice(message):
    bot.send_message(message.chat.id, "Жеңіл ауруларға кеңес: жалбыз шайы – бас ауруға, ромашка – тыныштандыруға, зімбір – суық тиюге, Алоэ — қабынуды басып, жараны тез жазып, ішекті тазалап, иммунитетті табиғи жолмен нығайтатын өсімдік.")

# /warning командасы – қарсы көрсеткіштер
@bot.message_handler(commands=['warning'])
def send_warning(message):
    warning_text = (
        "⚠️ *Кейбір өсімдіктерді қолдануға қарсы көрсеткіштер:*\n\n"
        "*Алоэ:* Жүктілік кезінде қолдануға болмайды (жатыр бұлшықетін қоздырады), балаларға және бүйрек/ішек аурулары барларға сақтықпен. Аллергия туғызуы мүмкін.\n\n"
        "*Ромашка:* Жүктілік кезінде көп мөлшерде қолдануға болмайды. Эстроген деңгейіне әсер етуі мүмкін. Күрделі гүлділер тұқымдасына аллергиясы барларға жарамайды.\n\n"
        "*Зімбір:* Қан қысымы жоғары адамдарға, қан ұюы төмендегендерге, асқазан жарасы барларға және жүктілік кезінде үлкен мөлшерде сақтықпен қолдану керек.\n\n"
        "*Жалбыз:* Төмен қан қысымы барларға, балалар мен жүкті әйелдерге үлкен дозада қолдану ұсынылмайды. Ер адамдарда гормоналды әсері болуы мүмкін.\n\n"
        "☝️ Өсімдікті қолданбас бұрын міндетті түрде *дәрігермен кеңесу ұсынылады!*"
    )
    bot.send_message(message.chat.id, warning_text, parse_mode='Markdown')

# Өсімдік туралы ақпарат батырмасын басқанда – тізімді көрсетеміз
@bot.message_handler(func=lambda m: m.text == "Өсімдік туралы ақпарат")
def show_plants_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for plant in plants_data.keys():
        markup.add(types.KeyboardButton(plant))
    markup.add(types.KeyboardButton("◀️ Басты меню"))
    bot.send_message(message.chat.id, "Қай өсімдікті таңдайсыз?", reply_markup=markup)

# Басты менюге оралу
@bot.message_handler(func=lambda m: m.text == "◀️ Басты меню")
def back_to_main(message):
    send_welcome(message)

# Өсімдік атауын жазғанда – мәлімет көрсету
@bot.message_handler(func=lambda m: m.text in plants_data)
def send_plant_info(message):
    plant = message.text
    data = plants_data[plant]
    text = (
        f"*{plant}*\n\n"
        f"{data['info']}\n\n"
        f"*Қолдану әдістері:*\n{data['usage']}"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

print("✅ Бот іске қосылды!")
bot.infinity_polling()
