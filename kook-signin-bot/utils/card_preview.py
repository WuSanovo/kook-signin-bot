import os
from PIL import Image, ImageDraw, ImageFont
import qrcode
from io import BytesIO
import base64
import random


def generate_sign_card(user_data):
    """
    生成签到卡片预览
    :param user_data: 用户数据字典
    :return: 图片的base64编码URL
    """
    # 创建卡片背景
    width, height = 400, 200
    bg_color = (45, 45, 45)  # 深灰色背景
    card = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(card)

    # 添加装饰元素
    # 顶部装饰条
    draw.rectangle([0, 0, width, 20], fill=(70, 130, 180))  # 钢蓝色

    # 用户信息
    nickname = user_data['nickname'][:10]  # 限制长度
    points = user_data['points']
    continuous_days = user_data['continuous_days']
    rank = user_data['rank']

    # 字体
    try:
        title_font = ImageFont.truetype('arialbd.ttf', 24)
        text_font = ImageFont.truetype('arial.ttf', 16)
        small_font = ImageFont.truetype('arial.ttf', 12)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    # 标题
    draw.text((20, 30), f'签到成功！', fill=(255, 215, 0), font=title_font)  # 金色

    # 用户信息
    draw.text((20, 70), f'用户：{nickname}', fill=(255, 255, 255), font=text_font)
    draw.text((20, 100), f'积分：{points} 💰', fill=(100, 255, 100), font=text_font)
    draw.text((20, 130), f'连续：{continuous_days}天 🏆', fill=(100, 100, 255), font=text_font)

    # 排名
    rank_text = f'排名：第{rank}名'
    if rank == 1:
        rank_color = (255, 215, 0)  # 金色
    elif rank <= 3:
        rank_color = (192, 192, 192)  # 银色
    else:
        rank_color = (205, 127, 50)  # 铜色

    draw.text((20, 160), rank_text, fill=rank_color, font=small_font)

    # 右侧装饰
    # 生成随机图案
    for i in range(5):
        x = random.randint(300, 380)
        y = random.randint(40, 160)
        size = random.randint(2, 5)
        color = (random.randint(100, 255), random.randint(100, 255), random.randint(100, 255))
        draw.ellipse([x, y, x + size, y + size], fill=color)

    # 将图片转换为base64
    buffered = BytesIO()
    card.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()

    return f'data:image/png;base64,{img_str}'


