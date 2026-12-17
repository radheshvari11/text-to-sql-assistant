# Text-to-SQL Data Assistant

Ask business questions in plain English. The app uses **Google Gemini** to write SQL, runs it on a SQLite database built from the **Olist Brazilian E-Commerce** dataset, and shows the SQL, a results table and a chart.

## Features
- Natural language → SQL with Gemini
- Safety checks: read-only database, only single SELECT queries allowed
- Auto-retry: if the SQL fails, the error is sent back to Gemini to fix it
- Auto bar chart for category + number results
- Streamlit web interface

## Tech stack
Python, SQL (SQLite), Pandas, Plotly, Streamlit, Google Gemini API

## Project structure
| File | Purpose |

| `app.py` | Streamlit interface |
| `sql_generator.py` | Calls Gemini, validates SQL, retries on errors |
| `database.py` | Database connection, schema reader, query runner |
| `prompts.py` | Prompt templates |
| `load_data.py` | Loads the CSV files into SQLite |

## Setup
1. `pip install -r requirements.txt`
2. Download the Olist dataset from Kaggle and place the CSV files in `data/`
3. `python load_data.py`
4. Copy `.env.example` to `.env` and add your Gemini API key
5. `streamlit run app.py`

## Example questions
- What are the top 5 product categories by number of orders?
- How many orders were placed each month?
- Which 10 cities have the most customers?

## Screenshots
_Add screenshots here._
