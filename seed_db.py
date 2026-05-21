"""
reports.py - Export transactions and summaries to CSV and Excel.
"""

import csv
import os
from pathlib import Path
from datetime import datetime

try:
    import pandas as pd
    PANDAS_OK = True
except ImportError:
    PANDAS_OK = False

import database as db

EXPORT_DIR = Path("exports")


def _ensure_export_dir():
    EXPORT_DIR.mkdir(exist_ok=True)


def _timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


# ── CSV export ─────────────────────────────────────────────────────────────────

def export_transactions_csv(rows=None) -> str:
    _ensure_export_dir()
    if rows is None:
        rows = db.get_all_transactions()
    fname = EXPORT_DIR / f"transactions_{_timestamp()}.csv"
    with open(fname, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Date", "Type", "Category", "Amount", "Description"])
        for r in rows:
            writer.writerow([r["id"], r["date"], r["type"],
                             r["category"], r["amount"], r["description"]])
    return str(fname)


def export_monthly_summary_csv() -> str:
    _ensure_export_dir()
    rows = db.monthly_summary()
    fname = EXPORT_DIR / f"monthly_summary_{_timestamp()}.csv"
    with open(fname, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Month", "Income (₹)", "Expense (₹)", "Net Savings (₹)"])
        for r in rows:
            writer.writerow([r["ym"], r["income"], r["expense"],
                             r["income"] - r["expense"]])
    return str(fname)


def export_category_report_csv() -> str:
    _ensure_export_dir()
    rows = db.category_expense_report()
    fname = EXPORT_DIR / f"category_report_{_timestamp()}.csv"
    with open(fname, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "Total Expenses (₹)"])
        for r in rows:
            writer.writerow([r["category"], r["total"]])
    return str(fname)


# ── Excel export ───────────────────────────────────────────────────────────────

def export_transactions_excel(rows=None) -> str:
    if not PANDAS_OK:
        raise ImportError("pandas / openpyxl not installed.")
    _ensure_export_dir()
    if rows is None:
        rows = db.get_all_transactions()
    data = [{
        "ID": r["id"], "Date": r["date"], "Type": r["type"],
        "Category": r["category"], "Amount (₹)": r["amount"],
        "Description": r["description"]
    } for r in rows]
    df = pd.DataFrame(data)
    fname = EXPORT_DIR / f"transactions_{_timestamp()}.xlsx"

    with pd.ExcelWriter(str(fname), engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Transactions")

        # Monthly summary sheet
        ms = db.monthly_summary()
        if ms:
            ms_data = [{
                "Month": r["ym"],
                "Income (₹)": r["income"],
                "Expense (₹)": r["expense"],
                "Net Savings (₹)": r["income"] - r["expense"]
            } for r in ms]
            pd.DataFrame(ms_data).to_excel(writer, index=False, sheet_name="Monthly Summary")

        # Category sheet
        cat = db.category_expense_report()
        if cat:
            cat_data = [{"Category": r["category"], "Total (₹)": r["total"]} for r in cat]
            pd.DataFrame(cat_data).to_excel(writer, index=False, sheet_name="Category Report")

    return str(fname)
