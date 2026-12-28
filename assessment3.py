import psycopg2

conn = None
cursor = None
test_ride_id = 999999

try:
    # 1. Connect to the database
    conn = psycopg2.connect(
        host="localhost",
        database="Data 2",
        user="postgres",
        password="prem123",
        port=5432
    )

    cursor = conn.cursor()
    print("Database connected successfully!")

    # 2. Retrieve all rides
    print("\n--- All Rides ---")
    cursor.execute("SELECT * FROM rides")

    for row in cursor.fetchall():
        print(row)

    # Retrieve completed rides
    print("\n--- Completed Rides ---")
    cursor.execute(
        "SELECT * FROM rides WHERE ride_status = %s",
        ("completed",)
    )

    for row in cursor.fetchall():
        print(row)

    # 3. Insert a new test ride
    cursor.execute(
        """
        INSERT INTO rides (
            ride_id, driver_name, pickup_city, dropoff_city,
            fare_amount, rating, ride_status, requested_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            test_ride_id, "Test Driver", "Kathmandu", "Lalitpur",
            500.00, 4.5, "completed", "2025-02-01 12:00:00"
        )
    )
    conn.commit()
    print("\nTest ride inserted successfully!")

    # 4. Update the test ride fare
    cursor.execute(
        """
        UPDATE rides
        SET fare_amount = %s
        WHERE ride_id = %s
        """,
        (650.00, test_ride_id)
    )
    conn.commit()
    print("Test ride fare updated successfully!")

    # Verify the updated fare
    cursor.execute(
        "SELECT * FROM rides WHERE ride_id = %s",
        (test_ride_id,)
    )
    print("Updated ride:", cursor.fetchone())

    # 5. Delete the test ride
    cursor.execute(
        "DELETE FROM rides WHERE ride_id = %s",
        (test_ride_id,)
    )
    conn.commit()
    print("Test ride deleted successfully!")

    # Verify deletion
    cursor.execute(
        "SELECT * FROM rides WHERE ride_id = %s",
        (test_ride_id,)
    )
    print("Ride after deletion:", cursor.fetchone())

# 6. Handle database errors
except psycopg2.Error as e:
    if conn is not None:
        conn.rollback()
    print("Database error:", e)

# Close database resources
finally:
    if cursor is not None:
        cursor.close()
    if conn is not None:
        conn.close()
        print("Database connection closed.")