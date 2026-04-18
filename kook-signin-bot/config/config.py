import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # 数据库配置
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///kook_signin.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')

    # Web面板配置
    ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
    ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')

    # Kook机器人配置
    KOOK_TOKEN = os.getenv('KOOK_TOKEN', '')

    # 签到配置
    DAILY_BASE_REWARD = 10
    CONTINUOUS_3_DAYS_REWARD = 10
    CONTINUOUS_7_DAYS_REWARD = 20
    FIRST_SIGN_BONUS = 10

    # Web服务器配置
    WEB_HOST = '0.0.0.0'
    WEB_PORT = 5000


