-- Ardita Mrapshtija 
-- 10/29/2026

USE sakila;
SELECT AVG(rental_rate) FROM film; 
-- returns 1 row
SELECT title, rental_rate, ROUND(rental_rate) AS rounded_rate
FROM film;
-- returns 1000 rows 
-- Round is a scalar function because it applied the rounding to all outputs on the table.

-- PART A: Conversion functions 
SELECT  rental_id,
		rental_date,
		CAST(rental_date AS DATE) AS rental_day,
        CAST(rental_date AS TIME) AS rental_time
FROM rental
LIMIT 10;
-- Rental day for rental_id 1 is 2005-05-2024

SELECT title,
		CONVERT(rental_rate, CHAR) AS rate_as_text,
        CAST(rental_duration AS DECIMAL (5,2)) AS duration_decimal,
        CAST(rental_rate AS SIGNED) AS rate_as_integer
FROM film 
LIMIT 10;
-- CAST(4.99 AS SIGNED) returns 5
SELECT film_id,
		CONV(film_id,10,20) AS binary_id,
        CONV(film_id, 10, 16) AS hex_id
FROM film
WHERE film_id IN (10, 255);
-- Binary ID is CF, hex id is FF

-- PART B: String fuctions 
SELECT customer_id,
		CONCAT_WS(' ', first_name, last_name) AS full_name,
        CONCAT_WS(' ', last_name, first_name) AS directory_name,
        LOWER(email) AS clean_email
FROM customer 
LIMIT 10;
