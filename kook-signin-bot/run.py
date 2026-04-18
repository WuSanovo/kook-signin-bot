import os
import threading
from bot.bot import KookSignBot
from web.app import app
import time


def start_bot():
    """启动机器人"""
    bot = KookSignBot()
    bot.run()


def start_web():
    """启动Web面板"""
    app.run(host='0.0.0.0', port=5000, debug=False)


if __name__ == '__main__':
    # 初始化数据库
    from database.init_db import init_database

    init_database()

    print('🚀 启动Kook签到机器人系统...')
    print('🤖 启动机器人服务...')
    print('🌐 启动Web管理面板...')

    # 创建两个线程分别运行机器人和Web服务
    bot_thread = threading.Thread(target=start_bot, daemon=True)
    web_thread = threading.Thread(target=start_web, daemon=True)

    bot_thread.start()
    web_thread.start()

    print('✅ 系统启动成功！')
    print('🔗 Web管理面板地址: http://localhost:5000')
    print('📝 请使用管理员账号登录')

    # 保持主线程运行
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print('🛑 正在关闭系统...')


