# 💰 Personal Finance Tracker

A fully-featured **command-line finance management application** built with Python.
Track income and expenses, generate visual reports, export data, and stay on top of your budget — all from the terminal.

---

## 📁 Project Structure

```
finance_tracker/
├── main.py           # Entry point — menu-driven CLI
├── database.py       # SQLite operations (CRUD, queries, budgets, recurring)
├── reports.py        # Export to CSV and Excel (.xlsx)
├── charts.py         # Pie & bar charts using matplotlib
├── utils.py          # Validation, coloured output, PIN auth, table printer
├── seed_db.py        # One-time script to populate sample data
├── sample_data.csv   # 34 sample transactions (Jan–May 2025)
├── requirements.txt  # Python dependencies
├── finance.db        # SQLite database (auto-created on first run)
└── exports/          # All generated CSV, Excel, and PNG files
```

---

## ⚙️ Setup

### 1. Clone / Download the project

```bash
git clone <your-repo-url>
cd finance_tracker
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. (Optional) Load sample data

```bash
python seed_db.py
```

### 5. Launch the app

```bash
python main.py
```

---

## 🖥️ CLI Menu Overview

```
╔══════════════════════════════════════════════════════╗
║       💰  Personal Finance Tracker  💰               ║
║          Track · Analyse · Grow                      ║
╚══════════════════════════════════════════════════════╝

  [1]  ➕  Add Income
  [2]  ➖  Add Expense
  [3]  📋  View All Transactions
  [4]  🔍  Search Transactions
  [5]  📅  Monthly Summary
  [6]  📊  Category-wise Expense Report
  [7]  💾  Export Reports
  [8]  📈  Generate Charts
  [9]  ⚙️   Settings & Tools
  [0]  🚪  Exit
```

---

## ✨ Features

### Core
| Feature | Description |
|--------|-------------|
| Add Income | Date, category, amount, optional description |
| Add Expense | Same fields + expense-specific categories |
| View All | Full transaction table with totals |
| Search | Filter by date fragment and/or category |
| Monthly Summary | Income, Expenses, Net Savings per month |
| Category Report | Ranked expense breakdown with % share |

### Export (→ `exports/` folder)
| Export | Format |
|--------|--------|
| All Transactions | CSV |
| All Transactions | Excel (multi-sheet: transactions, monthly summary, category report) |
| Monthly Summary | CSV |
| Category Report | CSV |

### Charts (→ `exports/` folder)
| Chart | Type | Description |
|-------|------|-------------|
| Expense Categories | Pie | Category-wise share of total spending |
| Monthly Trends | Bar | Income vs Expenses vs Savings per month |

All charts are saved as **PNG** files with dark-theme styling.

### Settings & Tools
| Tool | Description |
|------|-------------|
| PIN Protection | Set a 4-digit PIN; 3 attempts on launch |
| Budget Limits | Set monthly spending limits per category |
| Budget Warnings | Auto-alerts at ≥ 80 % of limit |
| Recurring Entries | Schedule entries for a fixed day each month |
| Auto-apply Recurring | Applied silently on launch if due today |
| Backup Database | Copy `finance.db` → `backup_finance.db` |
| Restore Database | Restore from backup (with confirmation) |
| Delete Transaction | Remove by ID |

---

## 📂 Income Categories

`Salary`, `Freelance`, `Investment`, `Gift`, `Other`

## 📂 Expense Categories

`Food`, `Rent`, `Transport`, `Entertainment`, `Health`, `Shopping`, `Education`, `Utilities`, `Other`

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `sqlite3` | Built-in — database storage |
| `csv` | Built-in — CSV export |
| `datetime` | Built-in — date handling |
| `pandas` | Excel export (multi-sheet) |
| `openpyxl` | Excel engine used by pandas |
| `matplotlib` | Chart generation |

Install all extras with:
```bash
pip install -r requirements.txt
```

---

## 🗃️ Database Schema

```sql
CREATE TABLE transactions (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    date        TEXT    NOT NULL,               -- YYYY-MM-DD
    type        TEXT    NOT NULL,               -- 'Income' or 'Expense'
    category    TEXT    NOT NULL,
    amount      REAL    NOT NULL,
    description TEXT    DEFAULT ''
);

CREATE TABLE budgets (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT    NOT NULL UNIQUE,
    limit_   REAL    NOT NULL
);

CREATE TABLE recurring (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    type         TEXT NOT NULL,
    category     TEXT NOT NULL,
    amount       REAL NOT NULL,
    description  TEXT DEFAULT '',
    day_of_month INTEGER NOT NULL DEFAULT 1
);
```

---

## 💡 Usage Tips

- **Date input**: Press **Enter** to use today's date automatically.
- **Category input**: Enter the number shown or type the category name.
- **Search**: Use partial dates like `2025-03` to find all March 2025 entries.
- **Budget alerts** fire automatically when you add any expense.
- **Recurring entries** are silently applied when you open the app on the scheduled day.
- All exports go to the `exports/` folder with timestamps in the filename.

---

## 🔒 PIN Protection

On first use, no PIN is set (open access).  
To enable PIN protection:

1. Go to **Settings & Tools → Set / Change PIN**
2. Enter a 4-digit PIN and confirm it
3. From the next launch, the PIN is required (3 attempts allowed)

The PIN is stored as a **SHA-256 hash** in a hidden file (`.pin_hash`) — never in plain text.

---

## 📸 Sample Output

```
══════════════════════════════════════════════════════
  Monthly Summary
══════════════════════════════════════════════════════
┌────────────────────────────────────────────────────┐
│  Month  │  Income (₹)  │  Expense (₹)  │  Net Savings  │
├────────────────────────────────────────────────────┤
│ 2025-05 │  ₹67,000.00  │   ₹24,700.00  │  ₹42,300.00  │
│ 2025-04 │  ₹55,000.00  │   ₹21,500.00  │  ₹33,500.00  │
│ 2025-03 │  ₹57,500.00  │   ₹20,500.00  │  ₹37,000.00  │
└────────────────────────────────────────────────────┘
```

---

## 🛠️ Extending the Project

- Add **user accounts** (extend the `budgets` table with a `user_id`)
- Connect a **Telegram bot** to add transactions remotely
- Build a **web dashboard** (Flask + Chart.js) on top of the same SQLite DB
- Add **currency conversion** for multi-currency tracking

---

## 📄 License

MIT — free to use, modify, and distribute.
