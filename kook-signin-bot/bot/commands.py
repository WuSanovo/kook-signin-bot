from datetime import datetime, timedelta
from database.database import db
from database.models import User, SignRecord
from utils.rewards import calculate_rewards
import pytz

BEIJING_TZ = pytz.timezone('Asia/Shanghai')


async def handle_sign_command(data: Message):
    user_id = data.user_id
    nickname = data.user_name

    # 获取或创建用户
    user = User.query.filter_by(kook_id=user_id).first()
    if not user:
        user = User(kook_id=user_id, nickname=nickname)
        db.session.add(user)
        db.session.commit()

    # 检查今日是否已签到
    today = datetime.now(BEIJING_TZ).date()
    today_record = SignRecord.query.filter_by(
        user_id=user.id,
        sign_date=today
    ).first()

    if today_record:
        return f'「{nickname}」今天已经签过到了哦！✨\n获得积分：{today_record.points_earned}'

    # 计算连续签到天数
    yesterday = today - timedelta(days=1)
    yesterday_record = SignRecord.query.filter_by(
        user_id=user.id,
        sign_date=yesterday
    ).first()

    continuous_days = 1
    if yesterday_record:
        continuous_days = yesterday_record.continuous_days + 1

    # 计算奖励
    rewards = calculate_rewards(continuous_days)
    is_first_sign = not SignRecord.query.filter_by(user_id=user.id).first()

    if is_first_sign:
        rewards['bonus'] += 10  # 首次签到额外奖励

    total_points = rewards['base'] + rewards['continuous'] + rewards['bonus']

    # 创建签到记录
    sign_record = SignRecord(
        user_id=user.id,
        sign_date=today,
        points_earned=total_points,
        is_first_sign=is_first_sign,
        continuous_days=continuous_days
    )

    # 更新用户积分
    user.points += total_points
    user.nickname = nickname

    db.session.add(sign_record)
    db.session.commit()

    # 生成签到消息
    message = f'🎉 「{nickname}」签到成功！\n'
    message += f'📅 日期：{today.strftime("%Y-%m-%d")}\n'
    message += f'🏆 连续签到：{continuous_days}天\n'
    message += f'💰 获得积分：{total_points}\n'
    message += f'📊 当前总积分：{user.points}\n'
    message += f'🎁 奖励详情：基础{rewards["base"]} + 连续{rewards["continuous"]} + 额外{rewards["bonus"]}'

    if is_first_sign:
        message += '\n✨ 首次签到额外奖励10积分！'

    return message


async def handle_query_command(data: Message):
    user_id = data.user_id
    user = User.query.filter_by(kook_id=user_id).first()

    if not user:
        return '❌ 未找到你的签到记录，请先签到！'

    # 获取最近7天的签到记录
    records = SignRecord.query.filter_by(user_id=user.id) \
        .order_by(SignRecord.sign_date.desc()) \
        .limit(7).all()

    if not records:
        return f'📋 「{user.nickname}」暂无签到记录'

    message = f'📊 「{user.nickname}」的签到记录\n'
    message += f'💰 当前总积分：{user.points}\n'
    message += '──────────────\n'

    for record in records:
        status = '✅' if record.sign_date == datetime.now(BEIJING_TZ).date() else '🔹'
        bonus_text = '✨(首次)' if record.is_first_sign else ''
        message += f'{status} {record.sign_date.strftime("%m-%d")} | {record.continuous_days}天连签 | +{record.points_earned}{bonus_text}\n'

    return message


async def handle_rank_command(data: Message):
    # 获取今日排行榜
    today = datetime.now(BEIJING_TZ).date()
    top_users = User.query.order_by(User.points.desc()).limit(10).all()

    message = '🏆 今日签到积分排行榜 🏆\n'
    message += '──────────────\n'

    for i, user in enumerate(top_users, 1):
        emoji = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f'{i}.'
        message += f'{emoji} {user.nickname[:8]}：{user.points}分\n'

    message += '\n💡 每日签到可获得积分，连续签到奖励更多！'
    return message


