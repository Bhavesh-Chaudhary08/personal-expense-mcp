
from datetime import datetime, date

from sqlalchemy import Boolean, Column, Date, DateTime, Integer, String, Numeric, UniqueConstraint

from .database import Base


class Expense(Base):

    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Numeric(12, 2), nullable=False)
    category = Column(String(50), nullable=False)
    description = Column(String(255), nullable=True)
    expense_date = Column(Date, default=date.today, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)


class Income(Base):

    __tablename__ = "income"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Numeric(12, 2), nullable=False)
    source = Column(String(100), nullable=False)
    description = Column(String(255), nullable=True)
    income_date = Column(Date, default=date.today, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)


class Budget(Base):

    __tablename__ = "budgets"

    __table_args__ = (
        UniqueConstraint(
            "category",
            "year",
            "month",
            name="unique_monthly_category_budget"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(50), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    year = Column(Integer, nullable=False)
    month = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now, nullable=False)



class SavingsGoal(Base):

    __tablename__ = "savings_goals"

    id = Column(Integer, primary_key=True, index=True)
    goal_name = Column(String(100), nullable=False)
    target_amount = Column(Numeric(12, 2), nullable=False)
    current_amount = Column(
        Numeric(12, 2),
        nullable=False,
        default=0
    )
    target_date = Column(Date, nullable=True)
    description = Column(String(255), nullable=True)
    created_at = Column(
        DateTime,
        default=datetime.now,
        nullable=False
    )



class RecurringTransaction(Base):
    __tablename__ = "recurring_transactions"

    id = Column(Integer, primary_key=True, index=True)

    transaction_type = Column(String(10), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)

    category = Column(String(50), nullable=True)
    source = Column(String(50), nullable=True)

    description = Column(String(255), nullable=True)

    frequency = Column(String(20), nullable=False)

    start_date = Column(Date, nullable=False)
    next_due_date = Column(Date, nullable=False)

    is_active = Column(Boolean, default=True, nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.now,
        nullable=False
    )