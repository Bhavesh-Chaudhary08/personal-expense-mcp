
from fastmcp import FastMCP
from datetime import date

from expense_mcp.database import create_tables
from expense_mcp.models import Expense, Income

from expense_mcp.crud import (
    add_expense as db_add_expense,
    get_expenses as db_get_expenses,
    update_expense as db_update_expense,
    delete_expense as db_delete_expense,
    add_income as db_add_income,
    get_incomes as db_get_incomes,
    update_income as db_update_income,
    delete_income as db_delete_income,
    get_balance as db_get_balance,
    get_monthly_summary as db_get_monthly_summary,
    get_category_breakdown as db_get_category_breakdown,
    compare_months as db_compare_months,
    set_budget as db_set_budget,
    get_budgets as db_get_budgets,
    get_budget_status as db_get_budget_status,
    add_savings_goal as db_add_savings_goal,
    get_savings_goals as db_get_savings_goals,
    update_savings_progress as db_update_savings_progress,
    delete_savings_goal as db_delete_savings_goal,
    get_financial_insights as db_get_financial_insights,
    add_recurring_transaction as db_add_recurring_transaction,
    get_recurring_transactions as db_get_recurring_transactions,
    toggle_recurring_transaction as db_toggle_recurring_transaction,
    get_due_recurring_transactions as db_get_due_recurring_transactions,
    delete_recurring_transaction as db_delete_recurring_transaction,
    complete_recurring_transaction as db_complete_recurring_transaction,
)


mcp = FastMCP("Personal Expense Tracker")

create_tables()


# ---------------- HEALTH CHECK ----------------

@mcp.tool
def health_check() -> str:
    """Check whether the expense tracker server is working."""
    return "Personal Expense Tracker MCP Server is working!"


# ---------------- EXPENSE TOOLS ----------------

@mcp.tool
def add_expense(
    amount_in_rupees: float,
    category: str,
    description: str = ""
) -> dict:
    """Add a new expense in INR."""

    if amount_in_rupees <= 0:
        raise ValueError("Expense amount must be greater than zero.")

    expense = db_add_expense(
        amount=amount_in_rupees,
        category=category,
        description=description
    )

    return {
        "status": "success",
        "expense_id": expense.id,
        "amount_in_rupees": str(expense.amount),
        "category": expense.category,
        "description": expense.description
    }


@mcp.tool
def get_expenses() -> list[dict]:
    """Retrieve all saved expenses in INR."""

    expenses = db_get_expenses()

    return [
        {
            "id": expense.id,
            "amount_in_rupees": str(expense.amount),
            "category": expense.category,
            "description": expense.description,
            "expense_date": str(expense.expense_date)
        }
        for expense in expenses
    ]


@mcp.tool
def update_expense(
    expense_id: int,
    amount_in_rupees: float | None = None,
    category: str | None = None,
    description: str | None = None
) -> dict:
    """Update an existing expense. Amount is in INR."""

    if amount_in_rupees is not None and amount_in_rupees <= 0:
        raise ValueError("Amount must be greater than zero.")

    expense = db_update_expense(
        expense_id=expense_id,
        amount=amount_in_rupees,
        category=category,
        description=description
    )

    if expense is None:
        return {"status": "error", "message": "Expense not found."}

    return {
        "status": "success",
        "expense_id": expense.id,
        "amount_in_rupees": str(expense.amount),
        "category": expense.category,
        "description": expense.description
    }


@mcp.tool
def delete_expense(expense_id: int) -> dict:
    """Delete an expense using its ID."""

    deleted = db_delete_expense(expense_id)

    if not deleted:
        return {"status": "error", "message": "Expense not found."}

    return {
        "status": "success",
        "message": f"Expense {expense_id} deleted successfully."
    }


# ---------------- INCOME TOOLS ----------------

@mcp.tool
def add_income(
    amount_in_rupees: float,
    source: str,
    description: str = ""
) -> dict:
    """Add a new income in INR."""

    if amount_in_rupees <= 0:
        raise ValueError("Income amount must be greater than zero.")

    income = db_add_income(
        amount=amount_in_rupees,
        source=source,
        description=description
    )

    return {
        "status": "success",
        "income_id": income.id,
        "amount_in_rupees": str(income.amount),
        "source": income.source,
        "description": income.description
    }


@mcp.tool
def get_incomes() -> list[dict]:
    """Retrieve all saved income records in INR."""

    incomes = db_get_incomes()

    return [
        {
            "id": income.id,
            "amount_in_rupees": str(income.amount),
            "source": income.source,
            "description": income.description,
            "income_date": str(income.income_date)
        }
        for income in incomes
    ]


@mcp.tool
def update_income(
    income_id: int,
    amount_in_rupees: float | None = None,
    source: str | None = None,
    description: str | None = None
) -> dict:
    """Update an existing income. Amount is in INR."""

    if amount_in_rupees is not None and amount_in_rupees <= 0:
        raise ValueError("Amount must be greater than zero.")

    income = db_update_income(
        income_id=income_id,
        amount=amount_in_rupees,
        source=source,
        description=description
    )

    if income is None:
        return {"status": "error", "message": "Income not found."}

    return {
        "status": "success",
        "income_id": income.id,
        "amount_in_rupees": str(income.amount),
        "source": income.source,
        "description": income.description
    }


@mcp.tool
def delete_income(income_id: int) -> dict:
    """Delete an income using its ID."""

    deleted = db_delete_income(income_id)

    if not deleted:
        return {"status": "error", "message": "Income not found."}

    return {
        "status": "success",
        "message": f"Income {income_id} deleted successfully."
    }


# ---------------- FINANCIAL ANALYTICS ----------------

@mcp.tool
def get_balance() -> dict:
    """Get total income, expenses and balance in INR."""

    balance = db_get_balance()

    return {
        "currency": "INR",
        "total_income": balance["total_income"],
        "total_expenses": balance["total_expenses"],
        "balance": balance["balance"]
    }


@mcp.tool
def get_monthly_summary(year: int, month: int) -> dict:
    """Get monthly income, expenses, savings and category breakdown in INR."""

    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12.")

    if year < 1:
        raise ValueError("Year must be a positive number.")

    summary = db_get_monthly_summary(year, month)

    return {
        "currency": "INR",
        **summary
    }




@mcp.tool
def get_category_breakdown(year: int, month: int) -> dict:
    """Get category-wise expense totals and percentages for a month in INR."""

    if month < 1 or month > 12:
        raise ValueError("Month must be between 1 and 12.")

    if year < 1:
        raise ValueError("Year must be a positive number.")

    breakdown = db_get_category_breakdown(year, month)

    return {
        "currency": "INR",
        **breakdown
    }




@mcp.tool
def compare_months(
    year1: int,
    month1: int,
    year2: int,
    month2: int
) -> dict:
    """Compare income, expenses and savings between two months in INR."""

    if year1 < 1 or year2 < 1:
        raise ValueError("Year must be a positive number.")

    if not (1 <= month1 <= 12) or not (1 <= month2 <= 12):
        raise ValueError("Month must be between 1 and 12.")

    comparison = db_compare_months(
        year1, month1, year2, month2
    )

    return {
        "currency": "INR",
        **comparison
    }




@mcp.tool
def set_budget(
    category: str,
    amount_in_rupees: float,
    year: int,
    month: int
) -> dict:
    """Set or update a monthly category budget in INR."""

    if amount_in_rupees <= 0:
        raise ValueError("Budget must be greater than zero.")

    budget = db_set_budget(
        category=category,
        amount=amount_in_rupees,
        year=year,
        month=month
    )

    return {
        "status": "success",
        "budget_id": budget.id,
        "category": budget.category,
        "amount_in_rupees": float(budget.amount),
        "year": budget.year,
        "month": budget.month
    }


@mcp.tool
def get_budgets(year: int, month: int) -> list[dict]:
    """Get all monthly budgets in INR."""

    if year < 1 or not (1 <= month <= 12):
        raise ValueError("Invalid year or month.")

    return db_get_budgets(year, month)


@mcp.tool
def get_budget_status(year: int, month: int) -> dict:
    """Compare monthly budgets with actual spending in INR."""

    if year < 1 or not (1 <= month <= 12):
        raise ValueError("Invalid year or month.")

    return {
        "currency": "INR",
        **db_get_budget_status(year, month)
    }




@mcp.tool
def add_savings_goal(
    goal_name: str,
    target_amount_in_rupees: float,
    current_amount_in_rupees: float = 0,
    description: str = ""
) -> dict:
    """Create a new savings goal in INR."""

    goal = db_add_savings_goal(
        goal_name=goal_name,
        target_amount=target_amount_in_rupees,
        current_amount=current_amount_in_rupees,
        description=description
    )

    return {
        "status": "success",
        "goal_id": goal.id,
        "goal_name": goal.goal_name,
        "target_amount_in_rupees": float(goal.target_amount),
        "current_amount_in_rupees": float(goal.current_amount)
    }


@mcp.tool
def get_savings_goals() -> list[dict]:
    """Get all savings goals with their progress."""

    return db_get_savings_goals()


@mcp.tool
def update_savings_progress(
    goal_id: int,
    amount_to_add_in_rupees: float
) -> dict:
    """Add savings to an existing goal in INR."""

    goal = db_update_savings_progress(
        goal_id=goal_id,
        amount_to_add=amount_to_add_in_rupees
    )

    if goal is None:
        return {
            "status": "error",
            "message": "Savings goal not found."
        }

    return {
        "status": "success",
        "goal_id": goal.id,
        "goal_name": goal.goal_name,
        "target_amount_in_rupees": float(goal.target_amount),
        "current_amount_in_rupees": float(goal.current_amount)
    }


@mcp.tool
def delete_savings_goal(goal_id: int) -> dict:
    """Delete a savings goal using its ID."""

    deleted = db_delete_savings_goal(goal_id)

    if not deleted:
        return {
            "status": "error",
            "message": "Savings goal not found."
        }

    return {
        "status": "success",
        "message": f"Savings goal {goal_id} deleted successfully."
    }



@mcp.tool
def get_financial_insights(year: int, month: int) -> dict:
    """Generate monthly financial insights and alerts in INR."""

    if year < 1 or not (1 <= month <= 12):
        raise ValueError("Invalid year or month.")

    return db_get_financial_insights(year, month)



@mcp.tool
def add_recurring_transaction(
    transaction_type: str,
    amount: float,
    frequency: str,
    start_date: str,
    category: str = "",
    source: str = "",
    description: str = ""
) -> dict:
    """Create a recurring income or expense schedule."""

    parsed_date = date.fromisoformat(start_date)

    return db_add_recurring_transaction(
        transaction_type=transaction_type,
        amount=amount,
        frequency=frequency,
        start_date=parsed_date,
        category=category,
        source=source,
        description=description
    )


@mcp.tool
def get_recurring_transactions(active_only: bool = True) -> list:
    """Retrieve recurring income and expense schedules."""

    return db_get_recurring_transactions(
        active_only=active_only
    )


@mcp.tool
def toggle_recurring_transaction(
    recurring_id: int,
    is_active: bool
) -> dict:
    """Activate or pause a recurring transaction."""

    return db_toggle_recurring_transaction(
        recurring_id=recurring_id,
        is_active=is_active
    )


@mcp.tool
def get_due_recurring_transactions() -> list:
    """Retrieve all active recurring transactions that are due."""

    return db_get_due_recurring_transactions()


@mcp.tool
def delete_recurring_transaction(recurring_id: int) -> dict:
    """Delete a recurring transaction schedule."""

    return db_delete_recurring_transaction(
        recurring_id=recurring_id
    )



@mcp.tool
def complete_recurring_transaction(recurring_id: int) -> dict:
    """Complete a due recurring transaction and create an actual income or expense record."""

    return db_complete_recurring_transaction(
        recurring_id=recurring_id
    )


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    mcp.run()
