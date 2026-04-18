def calculate_rewards(continuous_days):
    """
    计算签到奖励
    :param continuous_days: 连续签到天数
    :return: 奖励字典
    """
    base_reward = 10  # 基础奖励

    # 连续签到奖励
    continuous_reward = 0
    if continuous_days >= 7:
        continuous_reward = 20
    elif continuous_days >= 3:
        continuous_reward = 10
    elif continuous_days > 1:
        continuous_reward = 5

    # 随机额外奖励 (1-5分)
    import random
    bonus_reward = random.randint(1, 5)

    return {
        'base': base_reward,
        'continuous': continuous_reward,
        'bonus': bonus_reward,
        'total': base_reward + continuous_reward + bonus_reward
    }


