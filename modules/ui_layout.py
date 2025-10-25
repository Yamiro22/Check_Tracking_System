import PySimpleGUI as sg
from datetime import datetime
from modules import db_manager
from modules.report_exporter import export_summary_to_excel

def build_window():
    sg.theme("LightBlue2")

    layout_input = [
        [sg.Text("Name", size=(12,1)), sg.Input(key="-NAME-")],
        [sg.Text("Date (YYYY-MM-DD)", size=(12,1)), sg.Input(key="-DATE-", default_text=datetime.now().strftime("%Y-%m-%d"))],
        [sg.Text("Amount", size=(12,1)), sg.Input(key="-AMOUNT-")],
        [sg.Text("Description", size=(12,1)), sg.Input(key="-DESC-")],
        [sg.Button("Add Transaction", key="-ADD-")],
    ]

    layout_table = [
        [sg.Table(
            values=_rows_for_table(db_manager.get_all_transactions()),
            headings=["ID", "Name", "Date", "Amount", "Description"],
            key="-TABLE-",
            expand_x=True,
            expand_y=True,
            auto_size_columns=True,
            justification="left",
            num_rows=10,
            enable_events=False
        )],
        [sg.Text("Row ID to delete:"), sg.Input(key="-DELID-", size=(6,1)), sg.Button("Delete", key="-DEL-")],
        [sg.Button("Export Summary to Excel", key="-EXPORT-")],
        [sg.StatusBar("", size=(60,1), key="-STATUS-")],
    ]

    layout = [
        [sg.Frame("New Transaction", layout_input)],
        [sg.Frame("Records / Summary", layout_table)]
    ]

    return sg.Window("Check Tracking System", layout, finalize=True, resizable=True)

def _rows_for_table(transactions: list[dict]):
    table_rows = []
    for t in transactions:
        table_rows.append([
            t["id"],
            t["person_name"],
            t["date"],
            f"{t['amount']:.2f}",
            t["description"] or ""
        ])
    return table_rows

def handle_events(window, event, values, logger):
    if event == "-ADD-":
        try:
            name = values["-NAME-"].strip()
            date_str = values["-DATE-"].strip()
            amount = float(values["-AMOUNT-"])
            desc = values["-DESC-"].strip()

            db_manager.add_transaction(name, date_str, amount, desc)
            logger.info(f"Added transaction for {name}: {amount} on {date_str} ({desc})")

            # refresh table
            window["-TABLE-"].update(values=_rows_for_table(db_manager.get_all_transactions()))
            window["-STATUS-"].update("✅ Transaction added")

        except Exception as e:
            window["-STATUS-"].update(f"❌ Error: {e}")

    if event == "-DEL-":
        try:
            row_id = int(values["-DELID-"])
            db_manager.delete_transaction(row_id)
            logger.info(f"Deleted transaction ID {row_id}")
            window["-TABLE-"].update(values=_rows_for_table(db_manager.get_all_transactions()))
            window["-STATUS-"].update("🗑️ Transaction deleted")
        except Exception as e:
            window["-STATUS-"].update(f"❌ Error: {e}")

    if event == "-EXPORT-":
        try:
            all_tx = db_manager.get_all_transactions()
            export_path = export_summary_to_excel(all_tx)
            logger.info(f"Exported summary to {export_path}")
            window["-STATUS-"].update(f"📤 Exported: {export_path}")
        except Exception as e:
            window["-STATUS-"].update(f"❌ Error exporting: {e}")
