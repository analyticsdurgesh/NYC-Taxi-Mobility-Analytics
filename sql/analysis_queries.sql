-- Hourly demand and revenue
SELECT pickup_hour, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
FROM taxi_trips
GROUP BY pickup_hour
ORDER BY pickup_hour;

-- Top pickup zones
SELECT pickup_borough, pickup_zone, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
FROM taxi_trips
GROUP BY pickup_borough, pickup_zone
ORDER BY trips DESC
LIMIT 25;

-- Airport routes
SELECT pickup_zone, dropoff_zone, COUNT(*) AS trips, ROUND(AVG(total_amount), 2) AS avg_total_amount
FROM taxi_trips
WHERE pickup_zone LIKE '%Airport%' OR dropoff_zone LIKE '%Airport%'
GROUP BY pickup_zone, dropoff_zone
ORDER BY trips DESC
LIMIT 25;

-- Tip behavior by borough
SELECT pickup_borough, ROUND(AVG(tip_rate), 4) AS avg_tip_rate, ROUND(AVG(tip_amount), 2) AS avg_tip_amount, COUNT(*) AS trips
FROM taxi_trips
WHERE tip_rate BETWEEN 0 AND 1
GROUP BY pickup_borough
ORDER BY avg_tip_rate DESC;

-- Payment mix
SELECT payment_type, COUNT(*) AS trips, ROUND(SUM(total_amount), 2) AS revenue
FROM taxi_trips
GROUP BY payment_type
ORDER BY trips DESC;

