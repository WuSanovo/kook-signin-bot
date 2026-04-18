from database.database import db, init_db
from config.config import Config
from web.app import create_app
import os


def create_admin_user():
    """创建管理员用户"""
    from web.models import AdminUser

    # 确保在应用上下文中操作
    app = create_app()
    with app.app_context():
        admin = AdminUser.query.filter_by(username=Config.ADMIN_USERNAME).first()
        if not admin:
            admin = AdminUser(
                username=Config.ADMIN_USERNAME,
                password=Config.ADMIN_PASSWORD,  # 实际生产环境应使用哈希
                is_active=True
            )
            db.session.add(admin)
            db.session.commit()
            print(f'✅ 管理员用户 "{Config.ADMIN_USERNAME}" 创建成功')
        else:
            print(f'ℹ️ 管理员用户 "{Config.ADMIN_USERNAME}" 已存在')


def init_database():
    """初始化数据库"""
    print('🔧 正在初始化数据库...')
    init_db()
    create_admin_user()
    print('✅ 数据库初始化完成')


if __name__ == '__main__':
    init_database()