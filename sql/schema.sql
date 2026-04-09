-- Highest Passenger Routes
1. Which metro routes have the highest passenger traffic?

    SELECT 
    concat(From_Station ,"-", To_Station) AS Route,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Passengers DESC limit 1
    

2. Which routes generate the highest total revenue?

    SELECT 
    concat(From_Station , ' - ' ,To_Station) AS Route,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Revenue DESC limit 1


3. What is the average fare for each route?

    SELECT 
    concat(From_Station , ' - ', To_Station) AS Route,
    AVG(Fare) AS Avg_Fare
    FROM metro_trips
    GROUP BY From_Station, To_Station



4. Which routes have the longest travel distances?
    SELECT 
    concat(From_Station ,' - ', To_Station) AS Route,
    SUM(Distance_km) AS Total_Distance
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Total_Distance DESC limit 1


# ---------------- STATION ANALYSIS ---------------- #


5. Which stations have the highest number of trip departures?

    SELECT 
    From_Station,
    COUNT(*) AS Trip_Departures
    FROM metro_trips
    GROUP BY From_Station
    ORDER BY Trip_Departures DESC limit 1



6. Which stations receive the highest number of passengers?


    SELECT 
    To_Station,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY To_Station
    ORDER BY Total_Passengers DESC limit 1

7. What are the top 10 most frequently used metro stations?


    SELECT Station, COUNT(*) AS Usage_Count
    FROM (
        SELECT From_Station AS Station FROM metro_trips
        UNION ALL
        SELECT To_Station FROM metro_trips
    )
    GROUP BY Station
    ORDER BY Usage_Count DESC
    LIMIT 10

8. Which station pairs are most frequently used for travel?

    SELECT 
    From_Station,
    To_Station,
    COUNT(*) AS Trip_Count
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Trip_Count DESC limit 1


# ---------------- REVENUE ANALYSIS ---------------- #
9. What is the total revenue generated from all trips?


    SELECT 
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips


10. What is the average fare per trip?

    
    SELECT 
    AVG(Fare) AS Average_Fare
    FROM metro_trips





11. Which routes generate the highest revenue per kilometer?

    SELECT 
    concat(From_Station ,' - ' ,To_Station) AS Route,
    SUM(Fare * Passengers) / SUM(Distance_km) AS Revenue_Per_KM
    FROM metro_trips
    GROUP BY From_Station, To_Station
    ORDER BY Revenue_Per_KM DESC limit 1





12. Which ticket type generates the highest revenue?

    SELECT 
    Ticket_Type,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY Ticket_Type
    ORDER BY Total_Revenue DESC limit 1




# ---------------- PASSENGER ANALYSIS ---------------- #

13. What is the average number of passengers per trip?

    SELECT 
    AVG(Passengers) AS Avg_Passengers
    FROM metro_trips
 


14. Which trips recorded the highest passenger counts?


    SELECT 
    TripID,
    From_Station,
    To_Station,
    Passengers
    FROM metro_trips
    ORDER BY Passengers DESC
    LIMIT 10
   

15. What is the passenger distribution by ticket type?
    SELECT 
    Ticket_Type,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY Ticket_Type
    ORDER BY Total_Passengers DESC
  


16. What is the total passenger count for each station?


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



# ---------------- TRAVEL PATTERN ANALYSIS ---------------- #


17. How many trips occur during peak, off-peak, festival, and weekend conditions?

 
    SELECT 
    Remarks AS Travel_Condition,
    COUNT(*) AS Trip_Count
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Trip_Count DESC
  

18. Which travel condition generates the highest revenue?


    SELECT 
    Remarks AS Travel_Condition,
    SUM(Fare * Passengers) AS Total_Revenue
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Total_Revenue DESC limit 1
   


19. What is the monthly passenger trend across the dataset?

   
    SELECT 
    strftime('%Y-%m', Date) AS Month,
    SUM(Passengers) AS Total_Passengers
    FROM metro_trips
    GROUP BY Month
    ORDER BY Month


20. Which travel condition has the highest average passenger count per trip?
    SELECT 
    Remarks AS Travel_Condition,
    AVG(Passengers) AS Avg_Passengers
    FROM metro_trips
    GROUP BY Remarks
    ORDER BY Avg_Passengers DESC limit 1
   