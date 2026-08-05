from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    CheckConstraint,
)
from sqlalchemy.orm import relationship

from app.infrastructure.database import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    categories = relationship('Category', back_populates='user', cascade='all, delete-orphan')
    cards = relationship('Card', back_populates='user', cascade='all, delete-orphan')
    people = relationship('Person', back_populates='user', cascade='all, delete-orphan')
    purchases = relationship('Purchase', back_populates='user', cascade='all, delete-orphan')
    investments = relationship('Investment', back_populates='user', cascade='all, delete-orphan')
    assets = relationship('Asset', back_populates='user', cascade='all, delete-orphan')
    dividends = relationship('Dividend', back_populates='user', cascade='all, delete-orphan')
    goals = relationship('Goal', back_populates='user', cascade='all, delete-orphan')
    revenues = relationship('Revenue', back_populates='user', cascade='all, delete-orphan')
    expenses = relationship('Expense', back_populates='user', cascade='all, delete-orphan')
    notifications = relationship('Notification', back_populates='user', cascade='all, delete-orphan')


class Category(Base):
    __tablename__ = 'categories'
    __table_args__ = (
        UniqueConstraint('user_id', 'name', name='uq_categories_user_name'),
        Index('ix_categories_user_id_type', 'user_id', 'kind'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(100), nullable=False)
    kind = Column(String(20), nullable=False)
    color = Column(String(20), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='categories')


class Card(Base):
    __tablename__ = 'cards'
    __table_args__ = (
        UniqueConstraint('user_id', 'name', name='uq_cards_user_name'),
        CheckConstraint('limit_amount >= 0', name='ck_cards_limit_amount_non_negative'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(100), nullable=False)
    brand = Column(String(50), nullable=False)
    last_four_digits = Column(String(4), nullable=True)
    limit_amount = Column(Float, nullable=False, default=0.0)
    closing_day = Column(Integer, nullable=False)
    due_day = Column(Integer, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='cards')
    purchases = relationship('Purchase', back_populates='card')


class Person(Base):
    __tablename__ = 'people'
    __table_args__ = (
        UniqueConstraint('user_id', 'name', name='uq_people_user_name'),
        CheckConstraint('credit_limit >= 0', name='ck_people_credit_limit_non_negative'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(30), nullable=True)
    document = Column(String(50), nullable=True)
    kind = Column(String(20), nullable=False, default='supplier')
    credit_limit = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='people')
    purchases = relationship('Purchase', back_populates='person')


class Purchase(Base):
    __tablename__ = 'purchases'
    __table_args__ = (
        CheckConstraint('amount >= 0', name='ck_purchases_amount_non_negative'),
        CheckConstraint('installments_total >= 1', name='ck_purchases_installments_total_min'),
        Index('ix_purchases_user_id_date', 'user_id', 'purchase_date'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id', ondelete='SET NULL'), nullable=True)
    card_id = Column(Integer, ForeignKey('cards.id', ondelete='SET NULL'), nullable=True)
    person_id = Column(Integer, ForeignKey('people.id', ondelete='SET NULL'), nullable=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    store = Column(String(150), nullable=True)
    amount = Column(Float, nullable=False, default=0.0)
    installments_total = Column(Integer, nullable=False, default=1)
    status = Column(String(30), nullable=False, default='pending')
    purchase_date = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='purchases')
    category = relationship('Category')
    card = relationship('Card', back_populates='purchases')
    person = relationship('Person', back_populates='purchases')
    installments = relationship('Installment', back_populates='purchase', cascade='all, delete-orphan')


class Installment(Base):
    __tablename__ = 'installments'
    __table_args__ = (
        UniqueConstraint('purchase_id', 'number', name='uq_installments_purchase_number'),
        CheckConstraint('amount >= 0', name='ck_installments_amount_non_negative'),
        Index('ix_installments_due_date_status', 'due_date', 'status'),
    )

    id = Column(Integer, primary_key=True, index=True)
    purchase_id = Column(Integer, ForeignKey('purchases.id', ondelete='CASCADE'), nullable=False)
    number = Column(Integer, nullable=False)
    amount = Column(Float, nullable=False, default=0.0)
    due_date = Column(Date, nullable=False)
    status = Column(String(30), nullable=False, default='pending')
    paid_date = Column(Date, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    purchase = relationship('Purchase', back_populates='installments')


class Investment(Base):
    __tablename__ = 'investments'
    __table_args__ = (
        CheckConstraint('quantity >= 0', name='ck_investments_quantity_non_negative'),
        CheckConstraint('unit_price >= 0', name='ck_investments_unit_price_non_negative'),
        CheckConstraint('fees >= 0', name='ck_investments_fees_non_negative'),
        Index('ix_investments_user_id_date', 'user_id', 'purchase_date'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    asset_id = Column(Integer, ForeignKey('assets.id', ondelete='SET NULL'), nullable=True)
    kind = Column(String(50), nullable=False)
    broker = Column(String(100), nullable=True)
    quantity = Column(Float, nullable=False, default=0.0)
    unit_price = Column(Float, nullable=False, default=0.0)
    fees = Column(Float, nullable=False, default=0.0)
    purchase_date = Column(Date, nullable=False)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='investments')
    asset = relationship('Asset', back_populates='investments')


class Asset(Base):
    __tablename__ = 'assets'
    __table_args__ = (
        UniqueConstraint('user_id', 'ticker', name='uq_assets_user_ticker'),
        CheckConstraint('current_price >= 0', name='ck_assets_current_price_non_negative'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    ticker = Column(String(20), nullable=False)
    name = Column(String(100), nullable=False)
    kind = Column(String(50), nullable=False)
    current_price = Column(Float, nullable=False, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='assets')
    investments = relationship('Investment', back_populates='asset')
    dividends = relationship('Dividend', back_populates='asset')


class Dividend(Base):
    __tablename__ = 'dividends'
    __table_args__ = (
        UniqueConstraint('user_id', 'asset_id', 'date', name='uq_dividends_user_asset_date'),
        CheckConstraint('amount >= 0', name='ck_dividends_amount_non_negative'),
        Index('ix_dividends_user_id_date', 'user_id', 'date'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    asset_id = Column(Integer, ForeignKey('assets.id', ondelete='SET NULL'), nullable=True)
    date = Column(Date, nullable=False)
    amount = Column(Float, nullable=False, default=0.0)
    source = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='dividends')
    asset = relationship('Asset', back_populates='dividends')


class Goal(Base):
    __tablename__ = 'goals'
    __table_args__ = (
        CheckConstraint('target_amount >= 0', name='ck_goals_target_amount_non_negative'),
        CheckConstraint('current_amount >= 0', name='ck_goals_current_amount_non_negative'),
        Index('ix_goals_user_id_deadline', 'user_id', 'deadline'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    title = Column(String(150), nullable=False)
    target_amount = Column(Float, nullable=False, default=0.0)
    current_amount = Column(Float, nullable=False, default=0.0)
    deadline = Column(Date, nullable=False)
    category = Column(String(100), nullable=True)
    notes = Column(Text, nullable=True)
    is_completed = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='goals')


class Revenue(Base):
    __tablename__ = 'revenues'
    __table_args__ = (
        CheckConstraint('amount >= 0', name='ck_revenues_amount_non_negative'),
        Index('ix_revenues_user_id_date', 'user_id', 'date'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    description = Column(String(200), nullable=False)
    amount = Column(Float, nullable=False, default=0.0)
    date = Column(Date, nullable=False)
    category = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='revenues')


class Expense(Base):
    __tablename__ = 'expenses'
    __table_args__ = (
        CheckConstraint('amount >= 0', name='ck_expenses_amount_non_negative'),
        Index('ix_expenses_user_id_date', 'user_id', 'date'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    description = Column(String(200), nullable=False)
    amount = Column(Float, nullable=False, default=0.0)
    date = Column(Date, nullable=False)
    category = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='expenses')


class Notification(Base):
    __tablename__ = 'notifications'
    __table_args__ = (
        CheckConstraint('is_read IN (0, 1)', name='ck_notifications_is_read_bool'),
        Index('ix_notifications_user_id_created_at', 'user_id', 'created_at'),
    )

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    title = Column(String(150), nullable=False)
    message = Column(Text, nullable=False)
    is_read = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship('User', back_populates='notifications')


class Transaction(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    category = Column(String(100), nullable=False)
    amount = Column(Float, nullable=False)
    transaction_type = Column(String(20), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
