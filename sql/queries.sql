CREATE TABLE metro_trips (
    TripID INT PRIMARY KEY,
    Date DATETIME,
    From_Station VARCHAR(100),
    To_Station VARCHAR(100),
    Distance_km FLOAT,
    Fare FLOAT,
    Cost_per_passenger FLOAT,
    Passengers INT,
    Ticket_Type VARCHAR(50),
    Remarks VARCHAR(50)
);