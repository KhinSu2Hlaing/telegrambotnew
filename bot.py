#!/usr/bin/python3

import os
import time
import threading
from flask import Flask
import telebot
from telebot.types import ReplyKeyboardMarkup

API_TOKEN = os.getenv("BOT_TOKEN")
if not API_TOKEN:
    raise ValueError("BOT_TOKEN environment variable is missing")

bot = telebot.TeleBot(API_TOKEN, parse_mode=None)

keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
keyboard.add('သင်တန်းစုံစမ်းရန်')
keyboard.add('သင်တန်းကြေး')
keyboard.add('သင်တန်းချိန်များ')
keyboard.add('လိုင်စင်ဝန်ဆောင်မှု')
keyboard.add('အကူအညီ')


@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        'ဟုတ်ကဲ့မင်္ဂလာပါ။ ထွန်းတောက်ယာဉ်မောင်းအတတ်သင်တန်းကျောင်းမှကြိုဆိုပါတယ်။'
    )
    bot.send_message(message.chat.id, "လုပ်ဆောင်လိုသောအရာ:", reply_markup=keyboard)


@bot.message_handler(commands=['address'])
def address(message):
    bot.reply_to(
        message,
        'ယာဉ်မောင်းသင်တန်းကျောင်းလိပ်စာ- ၅၉လမ်း/၃၃+၃၄လမ်းကြား၊ ယာဉ်ပျံဘူတာတောင်ဘက်၊ ချမ်းအေးသာစံမြို့နယ်၊ မန္တလေးမြို့။ လူကြီးမင်းသိရှိလိုသောအကြောင်းအရာများအားအောက်ပါဖုန်းနံပါတ်များကိုဆက်သွယ်၍မေးမြန်းနိုင်ပါတယ်။ 09791188863,09792288863,09256388863'
    )


@bot.message_handler(func=lambda message: True)
def drive_class(message):
    text = message.text or ""

    if 'သင်တန်းစုံစမ်းရန်' in text:
        bot.reply_to(
            message,
            'ကျွန်တော်တို့သင်တန်းကျောင်းက၁၁ရက်သင်ပေးပါတယ်။ ၁၁ရက်မှာ ပထမဆုံးရက်နဲ့နောက်ဆုံးရက်ကတော့ သင်တန်းဖွင့်/ဆင်း ပုံစံမျိုးသင်ကြားပေးပါတယ်၊ ၅ရက်ကကျောင်းအတွင်းစာတွေ့/လက်တွေ့သင်ကြားရေးဖြစ်ပြီး၊ ကျန် ၄ရက်ကတော့ပြင်ပမောင်းသင်ကြားရေးဖြစ်ပါတယ်။'
        )
    elif 'သင်တန်းကြေး' in text:
        bot.reply_to(
            message,
            'သင်တန်းကြေးကတော့ EV-350000Ks၊ Honda Fit-250000Ks၊ Pick Up-230000Ksပါ။'
        )
    elif 'သင်တန်းချိန်များ' in text:
        bot.reply_to(
            message,
            'သင်တန်းချိန်တွေကတော့ မနက်၆နာရီကနေ ညနေ၆နာရီထိရှိပြီး၊ တစ်ချိန်လျှင်စာတွေ့နာရီဝက်၊ လက်တွေ့ ၁နာရီသင်ကြားပေးပါတယ်။'
        )
    elif 'လိုင်စင်ဝန်ဆောင်မှု' in text:
        bot.reply_to(
            message,
            'သင်တန်းသူ/သားများသာကူညီဆောင်ရွက်ပေးပါသည်။ လိုင်စင်ကြေး-130000Ks၊ (ခ)လိုင်စင်ဖြေလိုအပ်ချက်များ- မှတ်ပုံတင်မိတ္တူ-(1)စုံ၊ လိုင်စင်မူရင်း/မိတ္တူ-(၁)စုံ၊ လိုင်စင်ဓာတ်ပုံ-(၁)ပုံ ယူဆောင်လာပေးပါရန်။'
        )
    else:
        bot.reply_to(
            message,
            'ယာဉ်မောင်းသင်တန်းကျောင်းလိပ်စာ- ၅၉လမ်း/၃၃+၃၄လမ်းကြား၊ ယာဉ်ပျံဘူတာတောင်ဘက်၊ ချမ်းအေးသာစံမြို့နယ်၊ မန္တလေးမြို့။ လူကြီးမင်းသိရှိလိုသောအကြောင်းအရာများအားအောက်ပါဖုန်းနံပါတ်များကိုဆက်သွယ်၍မေးမြန်းနိုင်ပါတယ်။ 09791188863,09792288863,09256388863'
        )


def run_bot():
    while True:
        try:
            bot.infinity_polling(timeout=30, long_polling_timeout=30)
        except Exception as e:
            print(f"Bot crashed: {e}")
            time.sleep(5)


app = Flask(__name__)

@app.get("/")
def home():
    return "Bot is alive", 200


if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()

    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)