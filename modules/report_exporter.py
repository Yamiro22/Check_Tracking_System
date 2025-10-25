import os
import pandas as pd
from datetime import datetime
from modules.summary_logic import summarize_all

def export_summary_to_excel(all_transactions: list[dict], export_dir="exports/reports"):
    """Create an Excel file with per-person totals."""
    os.makedirs(export_dir, exist_ok=True)

    summary_dict = summarize_all(all_transactions)

    rows = []
    for person, stats in summary_dict.items():
        rows.append({
            "Person": person,
            "Total Paid": stats["total_paid"],
            "Total Deducted": stats["total_deducted"],
            "Balance": stats["balance"],
        })

    df = pd.DataFrame(rows)

    filename = f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    path = os.path.join(export_dir, filename)
    df.to_excel(path, index=False)

    return path
