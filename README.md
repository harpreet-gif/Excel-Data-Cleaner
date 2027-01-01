# DataFlow – Excel Data Cleaner & Report Generator

DataFlow is a Python-based web application that helps users clean Excel datasets, identify data quality issues, and generate cleaned Excel files. Built using Streamlit and Pandas, it provides a simple and interactive interface for performing common data-cleaning operations without writing code.

## 🚀 Live Demo

**Live Application:** [DataFlow – Excel Data Cleaner]([https://dataflow-excel.streamlit.app/])

## 📌 Project Overview

Working with Excel datasets often involves problems such as duplicate records, missing values, unnecessary spaces, and invalid email addresses.

DataFlow simplifies this process by providing an easy-to-use platform where users can upload Excel files, analyze their datasets, clean the data, and download the cleaned results.

## ✨ Features

- **Excel File Upload:** Upload Excel files (`.xlsx`) directly through the application.
- **Automatic Data Cleaning:** Remove duplicate records and unnecessary spaces from text data.
- **Duplicate Detection:** Identify and remove duplicate rows.
- **Email Validation:** Detect invalid email addresses.
- **Missing Value Analysis:** Identify missing values in the uploaded dataset.
- **Dataset Preview:** View uploaded and cleaned datasets.
- **Data Statistics:** Display useful information about the dataset, including original rows, final rows, duplicates removed, missing values, and invalid emails.
- **Excel Export:** Download the cleaned dataset as an Excel file.
- **Interactive Dashboard:** Explore the application through a user-friendly interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application and user interface |
| Pandas | Data manipulation and cleaning |
| OpenPyXL | Excel file processing |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
Excel-Data-Cleaner/
│
├── app.py              # Main Streamlit application
├── cleaner.py          # Data cleaning functions
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
├── .gitignore          # Files excluded from Git
│
└── sample_data/        # Sample Excel datasets (optional)
```

## ⚙️ Installation and Setup

Follow these steps to run DataFlow on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/harpreet-gif/Excel-Data-Cleaner.git
```

### 2. Navigate to the Project Directory

```bash
cd Excel-Data-Cleaner
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🧹 How to Use DataFlow

1. Open the DataFlow application.
2. Upload an Excel file (`.xlsx`).
3. View the uploaded dataset and its statistics.
4. Start the data-cleaning process.
5. Review the cleaned dataset.
6. Check the data-cleaning reports.
7. Download the cleaned Excel file.

## 📊 Data Cleaning Operations

DataFlow currently performs the following operations:

| Operation | Description |
|---|---|
| Column Name Cleaning | Removes unnecessary spaces from column names. |
| Text Cleaning | Removes leading and trailing spaces from text values. |
| Duplicate Removal | Identifies and removes duplicate rows. |
| Email Validation | Counts invalid email addresses in the email column. |
| Missing Value Analysis | Identifies missing values in the dataset. |

**Note:** Missing values are currently reported rather than automatically filled or removed. Invalid email addresses are identified and counted rather than automatically deleted.

## 📦 Dependencies

The project uses the following Python libraries:

```text
streamlit
pandas
openpyxl
```

All dependencies can be installed using:

```bash
pip install -r requirements.txt
```

## 🎯 Project Objectives

- Simplify Excel data-cleaning tasks.
- Reduce manual data-cleaning effort.
- Improve dataset quality.
- Identify common data inconsistencies.
- Generate clean and usable Excel files.
- Provide a simple web-based data-cleaning solution.

## 🔮 Future Enhancements

The following features can be considered for future versions:

- Support for CSV file uploads.
- Automatic handling of missing values.
- Advanced data validation.
- Data visualization and graphical reports.
- Custom data-cleaning options.
- Support for multiple Excel sheets.
- Downloadable cleaning summary reports.

## 👨‍💻 Author

**Harpreet Kaur**

GitHub: [@harpreet-gif](https://github.com/harpreet-gif)

## 📄 License

This project is available for educational and personal portfolio purposes.

---

⭐ If you find this project useful, consider giving the repository a star!
