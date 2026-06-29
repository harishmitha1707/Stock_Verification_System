# 📦 Stock Verification System

A desktop-friendly web application built with **Python & Streamlit** to streamline warehouse stock auditing. Scan barcodes case-by-case, compare against invoice data, and export detailed Excel reports — all in a clean, simple UI.

---

## 🚀 Features

- **Invoice Upload** — Load multiple `.xlsx` invoice files to set expected stock quantities
- **Case-by-Case Scanning** — Scan EAN barcodes for each case and track progress in real time
- **EAN Validation** — Automatically flags invalid barcodes (non-numeric, wrong length, invalid size codes)
- **Resume Audit** — Pick up any paused audit right where you left off
- **Completed Cases View** — Review all scanned cases with quantity summaries
- **Smart Reporting** — Filter results by Matched / Shortage / Excess with article-level search
- **Excel Export** — Download a multi-sheet report (Summary, Full Report, Shortage, Excess)
- **SQLite Database** — Lightweight local storage, no external database setup needed

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend / UI | Streamlit |
| Backend | Python 3 |
| Database | SQLite3 |
| Data Processing | Pandas |
| Excel I/O | OpenPyXL, XlsxWriter |

---

## 📂 Project Structure

```
Stock Verification System/
├── app.py                  # Entry point
├── requirements.txt        # Dependencies
├── pages/
│   ├── home.py             # Create / Resume audit
│   ├── scanner.py          # Barcode scanning per case
│   ├── completed_cases.py  # Case summary view
│   ├── case_detail.py      # Individual case detail
│   ├── resume_audit.py     # Resume existing audit
│   └── report.py           # Report generation & Excel export
├── database/
│   ├── db.py               # DB connection & table creation
│   ├── audit.py            # Audit CRUD operations
│   ├── case.py             # Case CRUD operations
│   ├── scan.py             # Scan CRUD operations
│   └── invoice.py          # Invoice item operations
├── utils/
│   └── style.py            # UI styling helpers
└── Sample Invoices/        # Sample .xlsx files for testing
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/harishmitha1707/stock-verification-system.git
cd stock-verification-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python -m streamlit run app.py
```

### 4. Open in browser
```
http://localhost:8501
```

---

## 📋 How to Use

1. **Create New Audit** — Upload invoice `.xlsx` files and set total case count
2. **Scan Products** — Enter or scan EAN barcodes into the scan box for each case
3. **Finish Case** — Mark a case complete once scan count matches expected quantity
4. **Add Next Case** — Move to the next case until all cases are done
5. **Generate Report** — View full audit report and download as Excel

---

## 📊 Sample Invoice Format

Your `.xlsx` invoice files should have at least these columns:

| EAN No | Qty |
|--------|-----|
| 1234567010 | 5 |
| 1234567020 | 3 |

Sample invoice files are included in the `Sample Invoices/` folder.

---

## 🔮 Future Improvements

- [ ] Barcode scanner hardware integration
- [ ] User authentication & multi-user support
- [ ] Cloud database support (PostgreSQL)
- [ ] Dashboard with audit history & analytics
- [ ] Mobile-responsive UI

---

## 👩‍💻 Author

**Harishmitha R**
- GitHub: [@harishmitha1707](https://github.com/harishmitha1707)

---

## 📄 License

This project is intended for portfolio and educational purposes.
