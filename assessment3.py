import psycopg2


# Q1. Connect to the Ride Booking Database
def connect_database():

    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="Data 2",
        user="postgres",
        password="YOUR_POSTGRES_PASSWORD"
    )

    print("Q1. Database Connected Successfully!")

    return conn


# Q2. Retrieve All Rides and Completed Rides
def retrieve_rides(cursor):

    print("\n========== Q2: RETRIEVE ALL RIDES ==========")

    cursor.execute("""
        SELECT *
        FROM rides
        ORDER BY ride_id;
    """)

    all_rides = cursor.fetchall()

    for ride in all_rides:
        print(ride)

    print("Total rides:", len(all_rides))

    print("\n========== COMPLETED RIDES ==========")

    cursor.execute("""
        SELECT *
        FROM rides
        WHERE ride_status = %s
        ORDER BY ride_id;
    """, ("completed",))

    completed_rides = cursor.fetchall()

    for ride in completed_rides:
        print(ride)

    print("Total completed rides:", len(completed_rides))


# Q3. Insert a New Test Ride
def insert_test_ride(cursor, conn):

    print("\n========== Q3: INSERT TEST RIDE ==========")

    cursor.execute("""
        INSERT INTO rides
        (ride_id, driver_name, fare_amount, ride_status)
        VALUES (%s, %s, %s, %s);
    """, (999999, "Test Driver", 300, "completed"))

    conn.commit()

    print("Test ride inserted successfully!")
    print("Ride ID: 999999")
    print("Driver: Test Driver")
    print("Fare: Rs. 300")


# Q4. Update the Fare for a Test Ride
def update_test_fare(cursor, conn):

    print("\n========== Q4: UPDATE TEST RIDE FARE ==========")

    cursor.execute("""
        UPDATE rides
        SET fare_amount = %s
        WHERE ride_id = %s;
    """, (500, 999999))

    conn.commit()

    if cursor.rowcount > 0:
        print("Test ride fare updated successfully!")
        print("New fare: Rs. 500")
    else:
        print("Test ride not found!")


# Q5. Delete the Test Ride
def delete_test_ride(cursor, conn):

    print("\n========== Q5: DELETE TEST RIDE ==========")

    cursor.execute("""
        DELETE FROM rides
        WHERE ride_id = %s;
    """, (999999,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Test ride deleted successfully!")
    else:
        print("Test ride not found!")


# Q6. Handle Errors and Close Database Resources
def main():

    conn = None
    cursor = None

    try:
        # Q1
        conn = connect_database()
        cursor = conn.cursor()

        # Q2
        retrieve_rides(cursor)

        # Q3
        insert_test_ride(cursor, conn)

        # Q4
        update_test_fare(cursor, conn)

        # Q5
        delete_test_ride(cursor, conn)

        print("\nAll Assessment 3 tasks completed successfully!")

    except Exception as e:

        print("\nDatabase Error:", e)

        if conn is not None:
            conn.rollback()

        print("Transaction rolled back.")

    finally:

        if cursor is not None:
            cursor.close()
            print("Cursor closed.")

        if conn is not None:
            conn.close()
            print("Database connection closed.")


# Run the program
if __name__ == "__main__":
    main()