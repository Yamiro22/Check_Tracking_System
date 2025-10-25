# 💸 Check Tracking System

## 📘 Overview

The **Check Tracking System** is a desktop finance management tool that records weekly payments, deductions, and running balances for each person.

It’s designed for **small business owners, HR departments, or finance managers** who handle multiple checks or weekly payments and need clear, trackable records.

Built with **Python, SQLite3, PySimpleGUI, and pandas** , this app combines automation, simplicity, and professional reporting — fully offline and easy to use.

---

## 🚀 Features

✅ Add payments or deductions with date & description

✅ Track all transactions in one table

✅ Calculate total paid, total deducted, and balance per person

✅ Delete incorrect entries easily

✅ Export summary reports to Excel

✅ Built-in logging system

✅ Fully offline — uses local SQLite database

---

## 🧱 Folder Structure

```
Check_Tracking_System/
│
├── data/                 # Local SQLite database (checks.db)
│
├── exports/              # Folder for exported reports
│   └── reports/
│
├── logs/                 # Application logs
│   └── app.log
│
├── modules/              # Core Python modules
│   ├── db_manager.py
│   ├── summary_logic.py
│   ├── report_exporter.py
│   └── ui_layout.py
│
├── main.py               # Application entry point
├── requirements.txt       # Dependencies list
├── .gitignore
├── LICENSE.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/Check_Tracking_System.git
cd Check_Tracking_System
```

### 2️⃣ Create a Virtual Environment

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate   # (Windows)
# source .venv/bin/activate  (Mac/Linux)
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Application

```bash
python main.py
```

---

## 🧮 Example Workflow

| Person | Date       | Amount | Description              |
| ------ | ---------- | ------ | ------------------------ |
| Waseem | 2025-10-01 | 1300   | Weekly Salary            |
| Waseem | 2025-10-02 | -50    | Deduction - Late Arrival |
| Lina   | 2025-10-03 | 800    | Weekly Salary            |
| Lina   | 2025-10-04 | -20    | Deduction - Damage Fee   |

**Summary Export Example (Excel):**

| Person | Total Paid | Total Deducted | Balance |
| ------ | ---------- | -------------- | ------- |
| Waseem | 1300       | 50             | 1250    |
| Lina   | 800        | 20             | 780     |

---

## 🧰 Tech Stack

| Component            | Technology            |
| -------------------- | --------------------- |
| Programming Language | Python 3.12           |
| GUI                  | PySimpleGUI           |
| Database             | SQLite3               |
| Data Export          | Pandas, OpenPyXL      |
| Logging              | Python logging module |

---

## 🧠 Future Enhancements

- Add monthly summary reports
- Include automatic backup system
- Add PDF export option
- Integrate matplotlib charts for visual insights
- Add login & user permissions for multi-user use

---

## 👤 Author

**Mohammed Yamin**

📍 Amman, Jordan

💼 Talent Acquisition Specialist & Python Developer

📧 [moyamingo1234@gmail.com](mailto:moyamingo1234@gmail.com)

---

## 📜 License

This project is licensed under the **MIT License** — see [LICENSE.txt](https://chatgpt.com/c/LICENSE.txt) for details.
