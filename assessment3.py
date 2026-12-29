import psycopg2

# 1. Connect to the Ride Booking Database

conn = psycopg2.connect(
    host="localhost",
    port="5432",
    database="Data 2",
)
