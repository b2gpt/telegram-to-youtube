from telethon import TelegramClient, events
import asyncio
import os
from datetime import datetime

api_id = 24378977             # apna api_id
api_hash = 'fad43dca16d4183c601a2e3e7eec7d44'  # apna api_hash
client = TelegramClient('session_name', api_id, api_hash)

@client.on(events.NewMessage(chats='@testingnowdone'))
async def handler(event):
    message = event.message
    title = message.message if message.message else f"Telegram Video {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    
    if message.video:
        path = await message.download_media(file='downloads/')
        print(f"Downloaded: {path}")
        # Ab YouTube upload aur JSON update ke liye function call karenge
        from youtube_upload import upload_video, update_json
        video_id = upload_video(path, title=title)
        update_json(video_id, title)

client.start()
asyncio.get_event_loop().run_forever()
