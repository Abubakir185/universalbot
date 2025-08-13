import logging
import os
from aiogram import Bot 
from dotenv import load_dotenv

load_dotenv()

CHANNELS_ID = os.getenv("CHANNELS_ID")

async def Check_subscription(bot: Bot, user_id: int):
    for channel_id in CHANNELS_ID.split():
        try:
            member = await bot.get_chat_member(chat_id=channel_id, user_id=user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except Exception as e:
            logging.error(f"Error checking subscription: {e}")
            return False
    return True
