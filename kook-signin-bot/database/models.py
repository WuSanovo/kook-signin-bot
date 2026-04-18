from datetime import datetime
from database.database import db


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    kook_id = db.Column(db.String(50), unique=True, nullable=False)
    nickname = db.Column(db.String(100), default='未知用户')
    avatar_url = db.Column(db.String(255), default='')
    points = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class SignRecord(db.Model):
    __tablename__ = 'sign_records'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    sign_date = db.Column(db.Date, nullable=False)
    points_earned = db.Column(db.Integer, default=0)
    is_first_sign = db.Column(db.Boolean, default=False)
    continuous_days = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('sign_records', lazy=True))


class RankRecord(db.Model):
    __tablename__ = 'rank_records'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, unique=True)
    top_users = db.Column(db.JSON, default=list)  # 存储排行榜数据
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
