from telethon.sync import TelegramClient

api_id = 8528347
api_hash = '25f2d92734f9805847a4ed739602b427'

# Use a session name (any string)
client = TelegramClient('channel', api_id, api_hash)

async def main():
    await client.start()
    
    # Fetch all your dialogs (chats, groups, channels)
    async for dialog in client.iter_dialogs():
        if dialog.is_channel:
            print(f"Channel Name: {dialog.name}")
            print(f"Username: {dialog.entity.username}")  # <-- this is the username
            print("-" * 40)

with client:
    client.loop.run_until_complete(main())
