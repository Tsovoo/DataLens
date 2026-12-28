# DataLens 📊

**An Open-Source Data Cleaning and Visualization Platform**

DataLens is a Python-based data analysis tool that helps users upload, explore, clean, and visualize datasets through a simple web interface.

## ✨ Features

- Upload CSV and Excel files.
- Preview uploaded datasets.
- View dataset statistics, including rows, columns, missing values, and duplicate rows.
- Detect missing values.
- Remove duplicate rows.
- Fill missing values automatically.
- Create interactive data visualizations:
  - Histogram
  - Bar Chart
  - Scatter Plot
- Download cleaned datasets as CSV files.

## 🛠️ Technologies

- Python 3.12
- Streamlit
- Pandas
- Plotly
- OpenPyXL
- Pytest
- Ruff
- uv

## 📁 Project Structure

```text
DataLens/
├── src/
│   └── datalens/
│       ├── __init__.py
│       ├── app.py
│       ├── processor.py
│       └── visualizer.py
├── tests/
│   └── test_processor.py
├── sample_data/
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DataLens.git
cd DataLens
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Run the application

```bash
uv run streamlit run src/datalens/app.py
```

The application will open in your browser.

## 🧪 Run Tests

```bash
uv run pytest -v
```

## 📊 How to Use

1. Open DataLens in your browser.
2. Upload a CSV or Excel dataset.
3. Preview your data and check dataset statistics.
4. Analyze missing values.
5. Select a visualization type.
6. Choose data cleaning operations.
7. Download the cleaned dataset.

## 🎯 Project Motivation

DataLens was developed to simplify common data preparation and visualization tasks. The project was inspired by practical data management needs encountered while working on WorldLens, an independent data-based information-sharing project.

## 📄 License

This project is licensed under the MIT License.