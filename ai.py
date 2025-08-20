from typing import Final
# from urllib import response
# from telegram import Bot
import asyncio
from pybit.unified_trading import HTTP
from dotenv import load_dotenv
import pandas as pd
import numpy as np
import os
from google import genai


load_dotenv()

API_KEY = os.getenv("API_KEY")
SECRET_KEY = os.getenv("API_SECRET")
TELEGRAM = os.getenv("TELEGRAM")
CHAT_ID = os.getenv('CHAT_ID')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

client = HTTP(demo=True, api_key=API_KEY,api_secret=SECRET_KEY)
gemini_client = genai.Client(api_key=GEMINI_API_KEY)

tp = 0.05
sl = 0.01
mode = 1
leverage = "20"
qty = 20


TOKEN: Final = TELEGRAM
CHAT_ID: Final = CHAT_ID

bot = Bot(token=TOKEN)


def process_data(response):
    try:
        data = response["result"]["list"]
        column = ["time", "open", "high", "low","close", "volume", "turnover"]
        df = pd.DataFrame(data, columns = column)
        df["time"] = pd.to_datetime(pd.to_numeric(df["time"]), unit="ms")
        df.set_index('time', inplace=True)
        df = df.astype(float)
    except Exception as err:
        print(f"can't process data due to some error", {err})
    finally:
        return df


def get_15_kline_data(symbol, interval = 15):
    try:
        response = client.get_kline(category="linear", symbol=symbol, interval=interval)
    except:
        print("error getting data")
    finally:
        return process_data(response)


def get_60_kline_data(symbol, interval = 60):
    try:
        response = client.get_kline(category="linear", symbol=symbol, interval=interval)
    except:
        print("error getting data")
    finally:
        return process_data(response)


def ai_chat():
    _15_min_candles = get_15_kline_data("ETHUSDT")

    _60_min_candles = get_60_kline_data("ETHUSDT")

    response = gemini_client.models.generate_content(
    model="gemini-2.5-flash", contents=f"I want to trade ETHUSDT on Bybit. What is the current market condition? provide current trend, the best price to buy or sell using support and resistance level. use this {_60_min_candles} as a higher timeframe and this {_15_min_candles} as an entry time frame. provide the answer in few word not more than 100 words. if the market is not suitable for trading, please say so.",
    )
    print(response.text)

ai_chat()