from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from datetime import datetime, timedelta
import pytz
import json

app = Flask(__name__)
app.config.from_object('config.config')

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

BEIJING_TZ = pytz.timezone('Asia/Shanghai')


class AdminUser(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    is_active = db.Column(db.Boolean, default=True)


@login_manager.user_loader
def load_user(user_id):
    return AdminUser.query.get(int(user_id))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = AdminUser.query.filter_by(username=username).first()
        if user and user.password == password:  # 实际项目中应使用哈希验证
            login_user(user)
            return redirect(url_for('dashboard'))
        return '用户名或密码错误', 401

    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))


@app.route('/')
@login_required
def dashboard():
    today = datetime.now(BEIJING_TZ).date()

    # 统计数据
    total_users = User.query.count()
    today_sign_count = SignRecord.query.filter_by(sign_date=today).count()
    total_points = db.session.query(db.func.sum(User.points)).scalar() or 0

    # 获取今日排行榜
    top_users = User.query.order_by(User.points.desc()).limit(10).all()

    return render_template('dashboard.html',
                           total_users=total_users,
                           today_sign_count=today_sign_count,
                           total_points=total_points,
                           top_users=top_users)


@app.route('/users')
@login_required
def users():
    page = request.args.get('page', 1, type=int)
    per_page = 20

    users = User.query.order_by(User.points.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return render_template('users.html', pagination=users)


@app.route('/user/<int:user_id>')
@login_required
def user_detail(user_id):
    user = User.query.get_or_404(user_id)
    records = SignRecord.query.filter_by(user_id=user_id) \
        .order_by(SignRecord.sign_date.desc()) \
        .limit(30).all()

    return render_template('user_detail.html', user=user, records=records)


@app.route('/api/rank-data')
@login_required
def rank_data():
    dates = []
    top_users_data = []

    # 获取最近7天的数据
    for i in range(7):
        date = datetime.now(BEIJING_TZ).date() - timedelta(days=i)
        dates.append(date.strftime('%m-%d'))

        top_users = User.query.order_by(User.points.desc()).limit(3).all()
        top_users_data.append([user.points for user in top_users])

    return jsonify({
        'dates': dates[::-1],
        'data': top_users_data[::-1]
    })


@app.route('/card-preview')
@login_required
def card_preview():
    # 生成卡片预览
    from utils.card_preview import generate_sign_card

    user = {
        'nickname': '测试用户',
        'points': 150,
        'continuous_days': 5,
        'rank': 3
    }

    card_url = generate_sign_card(user)
    return render_template('card_preview.html', card_url=card_url)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)