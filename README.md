# Personal Expense Tracker MCP

An AI-powered personal finance management system built with **Python, FastMCP, SQLAlchemy, and SQLite**. It exposes 27 Model Context Protocol (MCP) tools that allow AI assistants to manage expenses, income, budgets, savings goals, recurring transactions, and financial insights.

## Features

- **Expense Management:** Add, view, update, and delete expenses.
- **Income Management:** Track and manage income records.
- **Financial Analytics:** Check account balance, monthly summaries, category-wise spending, month comparisons, and financial insights.
- **Budget Management:** Create budgets and monitor budget status.
- **Savings Goals:** Create savings goals and update savings progress.
- **Recurring Transactions:** Schedule, view, complete, enable/disable, and delete recurring transactions.
- **Local Database:** Store financial records using SQLite.
- **AI Integration:** Expose financial operations to compatible AI assistants through MCP.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core programming language |
| FastMCP | MCP server and tool integration |
| SQLAlchemy | Database ORM |
| SQLite | Local database |
| uv | Python dependency and environment management |
| Model Context Protocol | Communication between AI assistants and tools |

## Project Structure

```text
personal-expense-mcp/
│
├── src/
│   └── expense_mcp/
│       ├── __init__.py
│       ├── server.py
│       ├── database.py
│       ├── models.py
│       └── crud.py
│
├── tests/
├── migrate_amounts.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Architecture

```mermaid
flowchart TD
    A["AI Assistant"] <-->|"MCP Protocol"| B["FastMCP Server"]
    B --> C["Expense Management"]
    B --> D["Income Management"]
    B --> E["Financial Analytics"]
    B --> F["Budget Management"]
    B --> G["Savings Goals"]
    B --> H["Recurring Transactions"]
    C --> I["CRUD Layer"]
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I
    I --> J["SQLAlchemy ORM"]
    J --> K[("SQLite Database")]
```

## Installation and Setup

### Prerequisites

- Python 3.12 or later
- Git
- uv package manager

### 1. Clone the repository

```bash
git clone https://github.com/Bhavesh-Chaudhary08/personal-expense-mcp.git
cd personal-expense-mcp
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Run the MCP server

```bash
uv run python src/expense_mcp/server.py
```

The server initializes the database tables when it starts.

## Available MCP Tools

This project provides **27 MCP tools** across the following categories.

### 1. Health Check

| Tool | Description |
|---|---|
| `health_check` | Check whether the MCP server is working |

### 2. Expense Management

| Tool | Description |
|---|---|
| `add_expense` | Add a new expense |
| `get_expenses` | Retrieve expense records |
| `update_expense` | Update an existing expense |
| `delete_expense` | Delete an expense |

### 3. Income Management

| Tool | Description |
|---|---|
| `add_income` | Add a new income record |
| `get_incomes` | Retrieve income records |
| `update_income` | Update an income record |
| `delete_income` | Delete an income record |

### 4. Financial Analytics

| Tool | Description |
|---|---|
| `get_balance` | Calculate total income, expenses, and balance |
| `get_monthly_summary` | Get a monthly financial summary |
| `get_category_breakdown` | Analyze expenses by category |
| `compare_months` | Compare financial data across months |
| `get_financial_insights` | Generate financial insights |

### 5. Budget Management

| Tool | Description |
|---|---|
| `set_budget` | Set a budget |
| `get_budgets` | Retrieve budgets |
| `get_budget_status` | Check budget utilization and status |

### 6. Savings Goals

| Tool | Description |
|---|---|
| `add_savings_goal` | Create a savings goal |
| `get_savings_goals` | Retrieve savings goals |
| `update_savings_progress` | Update savings progress |
| `delete_savings_goal` | Delete a savings goal |

### 7. Recurring Transactions

| Tool | Description |
|---|---|
| `add_recurring_transaction` | Create a recurring transaction schedule |
| `get_recurring_transactions` | Retrieve recurring transaction schedules |
| `toggle_recurring_transaction` | Enable or disable a recurring schedule |
| `get_due_recurring_transactions` | Retrieve transactions that are due |
| `delete_recurring_transaction` | Delete a recurring schedule |
| `complete_recurring_transaction` | Complete a due transaction and create its actual income or expense record |

## AI Assistant Integration

The MCP server can be connected to compatible AI assistants that support MCP.

### Claude Desktop Configuration

Add the following server entry to your Claude Desktop configuration file. Replace the example paths with the actual paths on your computer.

```json
{
  "mcpServers": {
    "personal-expense-mcp": {
      "command": "C:\\path\\to\\uv.exe",
      "args": [
        "--directory",
        "D:\\path\\to\\personal-expense-mcp",
        "run",
        "python",
        "src/expense_mcp/server.py"
      ]
    }
  }
}
```

If your configuration already contains other MCP servers, add this entry inside the existing `mcpServers` object instead of replacing the entire configuration.

Restart Claude Desktop after saving the configuration.

## Example AI Prompts

Once connected, you can ask your AI assistant questions such as:

- Add an expense of ₹450 under Food.
- Show all my recent expenses.
- What is my current account balance?
- Give me a financial summary for this month.
- Show my spending category breakdown.
- Compare my expenses between two months.
- Set a monthly budget for Shopping.
- How much of my budget have I used?
- Create a savings goal for ₹50,000.
- Show my savings goals and progress.
- Show my due recurring transactions.

## Database

The application uses SQLite with SQLAlchemy ORM.

Database tables are initialized automatically when the MCP server starts. The database is stored locally, so financial records remain on the machine running the server.

Database files and backups are excluded from Git using `.gitignore`.

## Security Notes

- Do not commit API keys, credentials, or private configuration files.
- Keep local database files and backups out of public repositories.
- Review database backups before sharing them.
- Use appropriate access controls when exposing the MCP server beyond your local machine.

## Future Enhancements

Potential improvements for future versions:

- Interactive financial dashboard
- Expense visualizations and reports
- Export financial reports to CSV or PDF
- Advanced spending pattern analysis
- Improved recurring transaction automation
- Additional AI-powered financial recommendations

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Make your changes.
4. Submit a pull request.

## License

No license has been specified yet. All rights reserved unless a license is added to this repository.

## Screenshots

### Expense and Income Management

View recorded expenses, income entries, and net balance through the AI assistant.

![Expense and Income Management](screenshots/expense-management.webp)

### Financial Analytics

View current balance, monthly financial summaries, savings, and category-wise spending insights.

![Financial Analytics](screenshots/financial-analytics.webp)

