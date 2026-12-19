
import calendar
from sqlalchemy import func
from datetime import date, timedelta

from expense_mcp.database import SessionLocal
from expense_mcp.models import Expense, Income, Budget, SavingsGoal, RecurringTransaction
from sqlalchemy.exc import IntegrityError


# ---------------- EXPENSE CRUD ----------------

def add_expense(amount: float, category: str, description: str = None):

    db = SessionLocal()

    try:
        expense = Expense(
            amount=amount,
            category=category,
            description=description
        )

        db.add(expense)
        db.commit()
        db.refresh(expense)

        return expense

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_expenses():

    db = SessionLocal()

    try:
        return (
            db.query(Expense)
            .order_by(Expense.expense_date.desc())
            .all()
        )

    finally:
        db.close()


def update_expense(
    expense_id: int,
    amount: float = None,
    category: str = None,
    description: str = None
):

    db = SessionLocal()

    try:
        expense = db.query(Expense).filter(
            Expense.id == expense_id
        ).first()

        if expense is None:
            return None

        if amount is not None:
            expense.amount = amount

        if category is not None:
            expense.category = category

        if description is not None:
            expense.description = description

        db.commit()
        db.refresh(expense)

        return expense

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def delete_expense(expense_id: int):

    db = SessionLocal()

    try:
        expense = db.query(Expense).filter(
            Expense.id == expense_id
        ).first()

        if expense is None:
            return False

        db.delete(expense)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ---------------- INCOME CRUD ----------------

def add_income(amount: float, source: str, description: str = None):

    db = SessionLocal()

    try:
        income = Income(
            amount=amount,
            source=source,
            description=description
        )

        db.add(income)
        db.commit()
        db.refresh(income)

        return income

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_incomes():

    db = SessionLocal()

    try:
        return (
            db.query(Income)
            .order_by(Income.income_date.desc())
            .all()
        )

    finally:
        db.close()


def update_income(
    income_id: int,
    amount: float = None,
    source: str = None,
    description: str = None
):

    db = SessionLocal()

    try:
        income = db.query(Income).filter(
            Income.id == income_id
        ).first()

        if income is None:
            return None

        if amount is not None:
            income.amount = amount

        if source is not None:
            income.source = source

        if description is not None:
            income.description = description

        db.commit()
        db.refresh(income)

        return income

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def delete_income(income_id: int):

    db = SessionLocal()

    try:
        income = db.query(Income).filter(
            Income.id == income_id
        ).first()

        if income is None:
            return False

        db.delete(income)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ---------------- FINANCIAL ANALYTICS ----------------

def get_balance():

    db = SessionLocal()

    try:
        total_income = (
            db.query(func.coalesce(func.sum(Income.amount), 0))
            .scalar()
        )

        total_expenses = (
            db.query(func.coalesce(func.sum(Expense.amount), 0))
            .scalar()
        )

        balance = total_income - total_expenses

        return {
            "total_income": float(total_income),
            "total_expenses": float(total_expenses),
            "balance": float(balance)
        }

    finally:
        db.close()



def get_monthly_summary(year: int, month: int):

    db = SessionLocal()

    try:
        # Selected month ki date range
        start_date = date(year, month, 1)

        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

        # Monthly income
        total_income = (
            db.query(func.coalesce(func.sum(Income.amount), 0))
            .filter(
                Income.income_date >= start_date,
                Income.income_date < end_date
            )
            .scalar()
        )

        # Monthly expenses
        total_expenses = (
            db.query(func.coalesce(func.sum(Expense.amount), 0))
            .filter(
                Expense.expense_date >= start_date,
                Expense.expense_date < end_date
            )
            .scalar()
        )

        # Category-wise expense breakdown
        category_breakdown = (
            db.query(
                Expense.category,
                func.sum(Expense.amount)
            )
            .filter(
                Expense.expense_date >= start_date,
                Expense.expense_date < end_date
            )
            .group_by(Expense.category)
            .all()
        )

        return {
            "year": year,
            "month": month,
            "total_income": float(total_income),
            "total_expenses": float(total_expenses),
            "savings": float(total_income - total_expenses),
            "category_breakdown": {
                category: float(amount)
                for category, amount in category_breakdown
            }
        }

    finally:
        db.close()




def get_category_breakdown(year: int, month: int):

    db = SessionLocal()

    try:
        start_date = date(year, month, 1)

        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

        category_data = (
            db.query(
                Expense.category,
                func.sum(Expense.amount).label("total")
            )
            .filter(
                Expense.expense_date >= start_date,
                Expense.expense_date < end_date
            )
            .group_by(Expense.category)
            .order_by(func.sum(Expense.amount).desc())
            .all()
        )

        total_expenses = sum(
            (amount for _, amount in category_data),
            0
        )

        breakdown = []

        for category, amount in category_data:

            percentage = (
                float(amount / total_expenses * 100)
                if total_expenses else 0
            )

            breakdown.append({
                "category": category,
                "total_amount": float(amount),
                "percentage": round(percentage, 2)
            })

        return {
            "year": year,
            "month": month,
            "total_expenses": float(total_expenses),
            "categories": breakdown
        }

    finally:
        db.close()




def compare_months(
    year1: int,
    month1: int,
    year2: int,
    month2: int
):

    db = SessionLocal()

    try:

        def get_month_data(year, month):

            start_date = date(year, month, 1)

            if month == 12:
                end_date = date(year + 1, 1, 1)
            else:
                end_date = date(year, month + 1, 1)

            income = (
                db.query(func.coalesce(func.sum(Income.amount), 0))
                .filter(
                    Income.income_date >= start_date,
                    Income.income_date < end_date
                )
                .scalar()
            )

            expenses = (
                db.query(func.coalesce(func.sum(Expense.amount), 0))
                .filter(
                    Expense.expense_date >= start_date,
                    Expense.expense_date < end_date
                )
                .scalar()
            )

            return {
                "income": float(income),
                "expenses": float(expenses),
                "savings": float(income - expenses)
            }

        first_month = get_month_data(year1, month1)
        second_month = get_month_data(year2, month2)

        expense_difference = (
            second_month["expenses"] - first_month["expenses"]
        )

        income_difference = (
            second_month["income"] - first_month["income"]
        )

        if first_month["expenses"] != 0:
            expense_change_percentage = (
                expense_difference / first_month["expenses"]
            ) * 100
        else:
            expense_change_percentage = None

        if first_month["income"] != 0:
            income_change_percentage = (
                income_difference / first_month["income"]
            ) * 100
        else:
            income_change_percentage = None

        return {
            "first_month": {
                "year": year1,
                "month": month1,
                **first_month
            },
            "second_month": {
                "year": year2,
                "month": month2,
                **second_month
            },
            "expense_difference": round(expense_difference, 2),
            "expense_change_percentage": (
                round(expense_change_percentage, 2)
                if expense_change_percentage is not None else None
            ),
            "income_difference": round(income_difference, 2),
            "income_change_percentage": (
                round(income_change_percentage, 2)
                if income_change_percentage is not None else None
            )
        }

    finally:
        db.close()



def set_budget(category: str, amount: float, year: int, month: int):
    db = SessionLocal()

    try:
        if amount <= 0:
            raise ValueError("Budget amount must be greater than zero.")

        if not category.strip():
            raise ValueError("Category cannot be empty.")

        if not (1 <= month <= 12):
            raise ValueError("Month must be between 1 and 12.")

        if year < 1:
            raise ValueError("Year must be positive.")

        existing_budget = (
            db.query(Budget)
            .filter(
                Budget.category == category,
                Budget.year == year,
                Budget.month == month
            )
            .first()
        )

        if existing_budget:
            existing_budget.amount = amount
            db.commit()
            db.refresh(existing_budget)
            return existing_budget

        budget = Budget(
            category=category,
            amount=amount,
            year=year,
            month=month
        )

        db.add(budget)
        db.commit()
        db.refresh(budget)

        return budget

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()




def get_budgets(year: int, month: int):
    db = SessionLocal()

    try:
        if year < 1:
            raise ValueError("Year must be positive.")

        if not (1 <= month <= 12):
            raise ValueError("Month must be between 1 and 12.")

        budgets = (
            db.query(Budget)
            .filter(
                Budget.year == year,
                Budget.month == month
            )
            .order_by(Budget.category)
            .all()
        )

        return [
            {
                "id": budget.id,
                "category": budget.category,
                "amount": float(budget.amount),
                "year": budget.year,
                "month": budget.month
            }
            for budget in budgets
        ]

    finally:
        db.close()




def get_budget_status(year: int, month: int):
    db = SessionLocal()

    try:
        if year < 1:
            raise ValueError("Year must be positive.")

        if not (1 <= month <= 12):
            raise ValueError("Month must be between 1 and 12.")

        budgets = (
            db.query(Budget)
            .filter(
                Budget.year == year,
                Budget.month == month
            )
            .all()
        )

        result = []

        for budget in budgets:

            actual_spending = (
                db.query(
                    func.coalesce(func.sum(Expense.amount), 0)
                )
                .filter(
                    Expense.category == budget.category,
                    Expense.expense_date >= date(year, month, 1),
                    Expense.expense_date < (
                        date(year + 1, 1, 1)
                        if month == 12
                        else date(year, month + 1, 1)
                    )
                )
                .scalar()
            )

            budget_amount = float(budget.amount)
            spent = float(actual_spending)

            remaining = budget_amount - spent

            percentage_used = (
                (spent / budget_amount) * 100
            )

            result.append({
                "category": budget.category,
                "budget": budget_amount,
                "spent": spent,
                "remaining": round(remaining, 2),
                "percentage_used": round(percentage_used, 2),
                "exceeded": spent > budget_amount
            })

        return {
            "year": year,
            "month": month,
            "budgets": result
        }

    finally:
        db.close()




def add_savings_goal(
    goal_name: str,
    target_amount: float,
    current_amount: float = 0,
    target_date: date | None = None,
    description: str = ""
):
    db = SessionLocal()

    try:
        if not goal_name.strip():
            raise ValueError("Goal name cannot be empty.")

        if target_amount <= 0:
            raise ValueError("Target amount must be greater than zero.")

        if current_amount < 0:
            raise ValueError("Current savings cannot be negative.")

        if current_amount > target_amount:
            raise ValueError("Current savings cannot exceed target amount.")

        goal = SavingsGoal(
            goal_name=goal_name,
            target_amount=target_amount,
            current_amount=current_amount,
            target_date=target_date,
            description=description
        )

        db.add(goal)
        db.commit()
        db.refresh(goal)

        return goal

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()




def get_savings_goals():
    db = SessionLocal()

    try:
        goals = (
            db.query(SavingsGoal)
            .order_by(SavingsGoal.created_at.desc())
            .all()
        )

        result = []

        for goal in goals:
            target = float(goal.target_amount)
            current = float(goal.current_amount)

            remaining = target - current
            percentage = (current / target) * 100

            result.append({
                "id": goal.id,
                "goal_name": goal.goal_name,
                "target_amount": target,
                "current_amount": current,
                "remaining_amount": round(remaining, 2),
                "percentage_completed": round(percentage, 2),
                "target_date": (
                    str(goal.target_date)
                    if goal.target_date else None
                ),
                "description": goal.description
            })

        return result

    finally:
        db.close()




def update_savings_progress(goal_id: int, amount_to_add: float):
    db = SessionLocal()

    try:
        if amount_to_add <= 0:
            raise ValueError("Amount must be greater than zero.")

        goal = (
            db.query(SavingsGoal)
            .filter(SavingsGoal.id == goal_id)
            .first()
        )

        if goal is None:
            return None

        new_amount = float(goal.current_amount) + amount_to_add

        if new_amount > float(goal.target_amount):
            raise ValueError("Savings cannot exceed the target amount.")

        goal.current_amount = new_amount

        db.commit()
        db.refresh(goal)

        return goal

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()




def delete_savings_goal(goal_id: int):
    db = SessionLocal()

    try:
        goal = (
            db.query(SavingsGoal)
            .filter(SavingsGoal.id == goal_id)
            .first()
        )

        if goal is None:
            return False

        db.delete(goal)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()



def get_financial_insights(year: int, month: int):

    if year < 1:
        raise ValueError("Year must be positive.")

    if not (1 <= month <= 12):
        raise ValueError("Month must be between 1 and 12.")

    # Monthly financial summary
    summary = get_monthly_summary(year, month)

    # Category-wise spending
    category_data = get_category_breakdown(year, month)

    # Monthly budget status
    budget_data = get_budget_status(year, month)

    # Savings goals
    savings_goals = get_savings_goals()

    # Highest spending category
    categories = category_data["categories"]

    highest_spending = (
        max(categories, key=lambda item: item["total_amount"])
        if categories else None
    )

    # Budget alerts: 80% or more used
    budget_alerts = []

    for budget in budget_data["budgets"]:
        if budget["percentage_used"] >= 80:
            budget_alerts.append({
                "category": budget["category"],
                "budget": budget["budget"],
                "spent": budget["spent"],
                "percentage_used": budget["percentage_used"],
                "exceeded": budget["exceeded"]
            })

    # Savings goal progress
    goal_insights = []

    for goal in savings_goals:
        goal_insights.append({
            "goal_name": goal["goal_name"],
            "target_amount": goal["target_amount"],
            "current_amount": goal["current_amount"],
            "remaining_amount": goal["remaining_amount"],
            "percentage_completed": goal["percentage_completed"]
        })

    return {
        "currency": "INR",
        "year": year,
        "month": month,
        "financial_summary": summary,
        "highest_spending_category": highest_spending,
        "budget_alerts": budget_alerts,
        "savings_goals": goal_insights
    }



def add_recurring_transaction(
    transaction_type: str,
    amount: float,
    frequency: str,
    start_date: date,
    category: str = "",
    source: str = "",
    description: str = ""
):
    valid_types = ["expense", "income"]
    valid_frequencies = ["daily", "weekly", "monthly", "yearly"]

    if transaction_type not in valid_types:
        raise ValueError("Transaction type must be expense or income.")

    if frequency not in valid_frequencies:
        raise ValueError("Invalid frequency.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if transaction_type == "expense" and not category:
        raise ValueError("Category is required for expenses.")

    if transaction_type == "income" and not source:
        raise ValueError("Source is required for income.")

    session = SessionLocal()

    try:
        recurring = RecurringTransaction(
            transaction_type=transaction_type,
            amount=amount,
            frequency=frequency,
            start_date=start_date,
            next_due_date=start_date,
            category=category or None,
            source=source or None,
            description=description or None
        )

        session.add(recurring)
        session.commit()
        session.refresh(recurring)

        return {
            "success": True,
            "recurring_id": recurring.id,
            "transaction_type": recurring.transaction_type,
            "amount": float(recurring.amount),
            "frequency": recurring.frequency,
            "next_due_date": recurring.next_due_date.isoformat()
        }

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()



def get_recurring_transactions(active_only: bool = True):

    session = SessionLocal()

    try:
        query = session.query(RecurringTransaction)

        if active_only:
            query = query.filter(
                RecurringTransaction.is_active == True
            )

        transactions = query.order_by(
            RecurringTransaction.next_due_date
        ).all()

        return [
            {
                "id": item.id,
                "transaction_type": item.transaction_type,
                "amount": float(item.amount),
                "category": item.category,
                "source": item.source,
                "description": item.description,
                "frequency": item.frequency,
                "start_date": item.start_date.isoformat(),
                "next_due_date": item.next_due_date.isoformat(),
                "is_active": item.is_active
            }
            for item in transactions
        ]

    finally:
        session.close()



def toggle_recurring_transaction(recurring_id: int, is_active: bool):

    session = SessionLocal()

    try:
        transaction = session.query(RecurringTransaction).filter(
            RecurringTransaction.id == recurring_id
        ).first()

        if not transaction:
            return {
                "success": False,
                "message": "Recurring transaction not found."
            }

        transaction.is_active = is_active

        session.commit()

        return {
            "success": True,
            "recurring_id": transaction.id,
            "is_active": transaction.is_active,
            "message": "Recurring transaction status updated."
        }

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()



def get_due_recurring_transactions():

    session = SessionLocal()

    try:
        today = date.today()

        transactions = session.query(RecurringTransaction).filter(
            RecurringTransaction.is_active == True,
            RecurringTransaction.next_due_date <= today
        ).order_by(
            RecurringTransaction.next_due_date
        ).all()

        return [
            {
                "id": item.id,
                "transaction_type": item.transaction_type,
                "amount": float(item.amount),
                "category": item.category,
                "source": item.source,
                "description": item.description,
                "frequency": item.frequency,
                "next_due_date": item.next_due_date.isoformat(),
                "days_overdue": (today - item.next_due_date).days
            }
            for item in transactions
        ]

    finally:
        session.close()



def delete_recurring_transaction(recurring_id: int):

    session = SessionLocal()

    try:
        transaction = session.query(RecurringTransaction).filter(
            RecurringTransaction.id == recurring_id
        ).first()

        if not transaction:
            return {
                "success": False,
                "message": "Recurring transaction not found."
            }

        session.delete(transaction)
        session.commit()

        return {
            "success": True,
            "recurring_id": recurring_id,
            "message": "Recurring transaction deleted successfully."
        }

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()



def calculate_next_due_date(current_date: date, frequency: str) -> date:

    if frequency == "daily":
        return current_date + timedelta(days=1)

    elif frequency == "weekly":
        return current_date + timedelta(weeks=1)

    elif frequency == "monthly":
        year = current_date.year
        month = current_date.month + 1

        if month > 12:
            month = 1
            year += 1

        day = min(
            current_date.day,
            calendar.monthrange(year, month)[1]
        )

        return date(year, month, day)

    elif frequency == "yearly":
        year = current_date.year + 1

        try:
            return current_date.replace(year=year)
        except ValueError:
            return current_date.replace(year=year, day=28)

    raise ValueError("Invalid frequency.")




def complete_recurring_transaction(recurring_id: int):

    session = SessionLocal()

    try:
        transaction = session.query(RecurringTransaction).filter(
            RecurringTransaction.id == recurring_id
        ).first()

        if not transaction:
            raise ValueError("Recurring transaction not found.")

        if not transaction.is_active:
            raise ValueError("Recurring transaction is inactive.")

        today = date.today()

        if transaction.next_due_date > today:
            raise ValueError("Transaction is not due yet.")

        # Create actual expense or income
        if transaction.transaction_type == "expense":

            actual_transaction = Expense(
                amount=transaction.amount,
                category=transaction.category,
                description=transaction.description,
                expense_date=today
            )

        else:

            actual_transaction = Income(
                amount=transaction.amount,
                source=transaction.source,
                description=transaction.description,
                income_date=today
            )

        session.add(actual_transaction)

        # Update next due date
        old_due_date = transaction.next_due_date

        transaction.next_due_date = calculate_next_due_date(
            old_due_date,
            transaction.frequency
        )

        session.commit()

        return {
            "success": True,
            "recurring_id": recurring_id,
            "transaction_type": transaction.transaction_type,
            "amount": float(transaction.amount),
            "completed_date": today.isoformat(),
            "previous_due_date": old_due_date.isoformat(),
            "next_due_date": transaction.next_due_date.isoformat(),
            "message": "Recurring transaction completed successfully."
        }

    except Exception:
        session.rollback()
        raise

    finally:
        session.close()