import streamlit as st
import pandas as pd
import sqlite3


def run_query(query):
    conn = sqlite3.connect("metro.db")
    df = pd.read_sql(query, conn)
    conn.close()
    return df

st.title("📊 Metro Query Analysis")

# Load Data
@st.cache_data
def load_data():
    conn = sqlite3.connect("metro.db")
    df = pd.read_sql("SELECT * FROM metro_trips", conn)
    conn.close()
    return df

df = load_data()

st.sidebar.title("Query Categories")

# ---------------- ROUTE ANALYSIS ---------------- #

st.header("🚉 Route Analysis")

if st.button("1. Which metro routes have the highest passenger traffic?"):

    query = """
     SELECT 
    concat(From_Station ,"-", To_Station) AS Route,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Passengers DESC limit 1
    
    """

    result = run_query(query)

    st.dataframe(result)


if st.button("2. Which routes generate the highest total revenue?"):

    query = """
    SELECT 
    concat(From_Station , ' - ' ,To_Station) AS Route,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Revenue DESC limit 1
    """

    result = run_query(query)

    st.dataframe(result)


if st.button("3. What is the average fare for each route?"):

    query = """
    SELECT 
    concat(From_Station , ' - ', To_Station) AS Route,
    AVG(Fare) AS Avg_Fare
    FROM metro_trips
    GROUP BY From_Station, To_Station
    """

    result = run_query(query)

    st.dataframe(result)


if st.button("4. Which routes have the longest travel distances?"):

    query = """
    SELECT 
    concat(From_Station ,' - ', To_Station) AS Route,
    SUM(Distance_km) AS Total_Distance
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Distance DESC limit 1
    """

    result = run_query(query)

    st.dataframe(result)




# ---------------- STATION ANALYSIS ---------------- #

st.header("🚏 Station Analysis")


if st.button("5. Which stations have the highest number of trip departures?"):

    query = """
    SELECT 
    From_Station,
    COUNT(*) AS Trip_Departures
    FROM metro_trips
    GROUP BY From_Station
    ORDER BY Trip_Departures DESC limit 1
    """

    result = run_query(query)

    st.subheader("Stations with Highest Trip Departures")
    st.dataframe(result)


if st.button("6. Which stations receive the highest number of passengers?"):

    query = """
    SELECT 
    To_Station,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY To_Station
    ORDER BY Total_Passengers DESC limit 1
    """

    result = run_query(query)

    st.subheader("Stations Receiving Highest Passengers")
    st.dataframe(result)

if st.button("7. What are the top 10 most frequently used metro stations?"):

    query = """
    SELECT Station, COUNT(*) AS Usage_Count
    FROM (
        SELECT From_Station AS Station FROM metro_trips
        UNION ALL
        SELECT To_Station FROM metro_trips
    )
    GROUP BY Station
    ORDER BY Usage_Count DESC
    LIMIT 10
    """

    result = run_query(query)

    st.subheader("Top 10 Most Used Stations")
    st.dataframe(result)

if st.button("8. Which station pairs are most frequently used for travel?"):

    query = """
    SELECT 
    From_Station,
    To_Station,
    COUNT(*) AS Trip_Count
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Trip_Count DESC limit 1
    """

    result = run_query(query)

    st.subheader("Most Frequent Station Pairs")
    st.dataframe(result)


# ---------------- REVENUE ANALYSIS ---------------- #

st.header("💰 Revenue Analysis")

if st.button("9. What is the total revenue generated from all trips?"):

    query = """
    SELECT 
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    """

    result = run_query(query)

    st.metric("Total Revenue Generated", f"{result.iloc[0,0]:,.2f}")

if st.button("10. What is the average fare per trip?"):

    query = """
    SELECT 
    AVG(Fare) AS Average_Fare
    FROM metro_trips
    """

    result = run_query(query)

    st.metric("Average Fare Per Trip", f"{result.iloc[0,0]:,.2f}")



if st.button("11. Which routes generate the highest revenue per kilometer?"):

    query = """
    SELECT 
    concat(From_Station ,' - ' ,To_Station) AS Route,
    SUM(Fare * Passengers) / SUM(Distance_km) AS Revenue_Per_KM
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Revenue_Per_KM DESC limit 1
    """

    result = run_query(query)

    st.subheader("Highest Revenue Per KM Routes")
    st.dataframe(result)



if st.button("12. Which ticket type generates the highest revenue?"):

    query = """
    SELECT 
    Ticket_Type,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY Ticket_Type
    ORDER BY Total_Revenue DESC limit 1
    """

    result = run_query(query)

    st.subheader("Revenue by Ticket Type")
    st.dataframe(result)




# ---------------- PASSENGER ANALYSIS ---------------- #

st.header("👥 Passenger Analysis")

if st.button("13. What is the average number of passengers per trip?"):

    query = """
    SELECT 
    AVG(Passengers) AS Avg_Passengers
    FROM metro_trips
    """

    result = run_query(query)

    st.metric("Average Passengers Per Trip", f"{result.iloc[0,0]:,.2f}")



if st.button("14. Which trips recorded the highest passenger counts?"):

    query = """
    SELECT 
    TripID,
    From_Station,
    To_Station,
    Passengers
    FROM metro_trips
    ORDER BY Passengers DESC
    LIMIT 10
    """

    result = run_query(query)

    st.subheader("Trips with Highest Passenger Count")
    st.dataframe(result)

if st.button("15. What is the passenger distribution by ticket type?"):

    query = """
    SELECT 
    Ticket_Type,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY Ticket_Type
    ORDER BY Total_Passengers DESC
    """

    result = run_query(query)

    st.subheader("Passenger Distribution by Ticket Type")
    st.dataframe(result)

    st.bar_chart(result.set_index("Ticket_Type"))


if st.button("16. What is the total passenger count for each station?"):

    query = """
    SELECT 
    Station,
    SUM(Passengers) AS Total_Passengers
    FROM (
        SELECT From_Station AS Station, Passengers FROM metro_trips
        UNION ALL
        SELECT To_Station, Passengers FROM metro_trips
    )
    GROUP BY Station
    ORDER BY Total_Passengers DESC
    """

    result = run_query(query)

    st.subheader("Total Passengers Per Station")
    st.dataframe(result)


# ---------------- TRAVEL PATTERN ANALYSIS ---------------- #

st.header("📈 Travel Pattern Analysis")

if st.button("17. How many trips occur during peak, off-peak, festival, and weekend conditions?"):

    query = """
    SELECT 
    Remarks AS Travel_Condition,
    COUNT(*) AS Trip_Count
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Trip_Count DESC
    """

    result = run_query(query)

    st.subheader("Trips by Travel Condition")
    st.dataframe(result)

    st.bar_chart(result.set_index("Travel_Condition"))

if st.button("18. Which travel condition generates the highest revenue?"):

    query = """
    SELECT 
    Remarks AS Travel_Condition,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Total_Revenue DESC limit 1
    """

    result = run_query(query)

    st.subheader("Revenue by Travel Condition")
    st.dataframe(result)

    st.bar_chart(result.set_index("Travel_Condition"))


if st.button("19. What is the monthly passenger trend across the dataset?"):

    query = """
    SELECT 
    strftime('%Y-%m', Date) AS Month,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY Month
    ORDER BY Month
    """

    result = run_query(query)

    st.subheader("Monthly Passenger Trend")
    st.dataframe(result)

    st.line_chart(result.set_index("Month"))

if st.button("20. Which travel condition has the highest average passenger count per trip?"):

    query = """
    SELECT 
    Remarks AS Travel_Condition,
    AVG(Passengers) AS Avg_Passengers
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Avg_Passengers DESC limit 1
    """

    result = run_query(query)

    st.subheader("Average Passenger by Travel Condition")
    st.dataframe(result)

    st.bar_chart(result.set_index("Travel_Condition"))