🚇 Metro Pulse Delhi Analytics
📌 Project Overview

Metro Pulse Delhi Analytics is a data analytics dashboard built using Python, SQL, and Streamlit to analyze metro transportation data.
The project provides insights into routes, stations, revenue, passengers, and travel patterns.

This project demonstrates end-to-end data analytics workflow:

Data Cleaning (Google Colab / Python)
SQL Data Analysis
Streamlit Dashboard
Business Insights
📁 Project Structure
metro-pulse-delhi-analytics/
│
├── source_data/
│       └── delhi_metro_trips.json
│
├── cleaned_data/
│       └── delhi_metro_trips.csv
│
├── notebooks/
│       └── data_cleaning.ipynb
│
├── sql/
│      ├── schema.sql
│      └── queries.sql
│
├── src/
│      └── database.py
│
├── pages/
│      ├── 1_Home.py
│      └── 2_Query.py
│
├── metro.db
├── app.py
├── requirements.txt
└── README.md
📊 Analysis Covered
🚉 Route Analysis
Highest passenger routes
Highest revenue routes
Average fare per route
Longest distance routes
🚏 Station Analysis
Highest departure stations
Highest passenger arrival stations
Top 10 most used stations
Most frequent station pairs
💰 Revenue Analysis
Total revenue generated
Average fare per trip
Highest revenue per kilometer
Revenue by ticket type
👥 Passenger Analysis
Average passengers per trip
Highest passenger trips
Passenger distribution by ticket type
Total passengers per station
📈 Travel Pattern Analysis
Trips by travel condition
Revenue by travel condition
Monthly passenger trend
Highest average passenger condition
🧹 Data Cleaning Steps
Loaded JSON dataset
Removed extra spaces in station names
Standardized station naming
Handled missing values
Converted date columns
Converted numeric columns
Checked outliers
Exported cleaned dataset
🛠 Tech Stack
Python
Pandas
SQLite
Streamlit
SQL
Google Colab
🚀 How to Run Project
Install Requirements
pip install -r requirements.txt
Create Database
python src/database.py
Run Streamlit App
python -m streamlit run app.py