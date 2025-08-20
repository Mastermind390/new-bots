from telethon.sync import TelegramClient, events
import re

api_id = 8528347
api_hash = '25f2d92734f9805847a4ed739602b427'
channel_username = '@cryptowithshola'

client = TelegramClient('session_name', api_id, api_hash)

@client.on(events.NewMessage(chats=channel_username))
async def handler(event):
    print(f"New message from chat_id={event.chat_id}, name={event.chat.title}")
    print(event.message.message)
    message = event.message.message
    if 'LIMIT ORDER' in message and 'ENTRY' in message:
        print("Signal received:", message)
        entry = re.search(r'ENTRY-([\d\.]+)', message)
        tp = re.search(r'TP-([\d\.]+)', message)
        sl = re.search(r'SL-([\d\.]+)', message)
        pair = re.search(r'([A-Z]+USDT)', message)
        side = 'BUY' if 'LONG' in message else 'SELL'

        if entry and tp and sl and pair:
            trade_signal = {
                'pair': pair.group(1),
                'side': side,
                'entry': float(entry.group(1)),
                'tp': float(tp.group(1)),
                'sl': float(sl.group(1))
            }
            print(trade_signal)
            # Call your trading function here
            # execute_trade(trade_signal)

client.start()
client.run_until_disconnected()
