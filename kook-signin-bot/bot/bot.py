import os
import time
from amiyabot import KOOKBotInstance, Message, Event
from database.database import init_db
from bot.commands import handle_sign_command, handle_query_command, handle_rank_command
from utils.rewards import calculate_rewards


class KookSignBot:
    def __init__(self):
        self.token = os.getenv('KOOK_TOKEN', '')
        self.bot = None
        init_db()

    async def start(self):
        self.bot = KOOKBotInstance(self.token)

        # 注册命令处理器
        @self.bot.on_message(command='签到')
        async def sign_in(data: Message):
            return await handle_sign_command(data)

        @self.bot.on_message(command='查询')
        async def query_record(data: Message):
            return await handle_query_command(data)

        @self.bot.on_message(command='排行榜')
        async def show_rank(data: Message):
            return await handle_rank_command(data)

        @self.bot.on_event('ready')
        async def on_ready(data: Event):
            print(f'机器人已启动，ID: {data.body.user_id}')

        await self.bot.start()

    def run(self):
        import asyncio
        asyncio.run(self.start())


if __name__ == '__main__':
    bot = KookSignBot()
    bot.run()


