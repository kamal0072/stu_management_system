from database import get_connection
import time


# Students Reconrds Inserted Function
def create_student(
        first_name,
        last_name,
        email,
        phone,
        age,
        gender,
        city,
        course,
        marks
):
    connection = get_connection()
    if not connection:
        print("Not Conneted..")
        return
    cursor = connection.cursor()
    query = """
INSERT INTO students (
        first_name,
        last_name,
        email,
        phone,
        age,
        gender,
        city,
        course,
        marks
) VALUEs (%s, %s, %s, %s, %s, %s, %s, %s, %s)
"""
    values = (
        first_name,
        last_name,
        email,
        phone,
        age,
        gender,
        city,
        course,
        marks
    )
    try:
        cursor.execute(query, values)
        connection.commit()
        print("Inserted..")
        print(f"stu Id : {cursor.lastrowid}")
    except Exception as err:
        connection.rollback()
        print(err)
    finally:
        cursor.close()
        connection.close()
        
# create_student("komal", "saini", "ko23@gmail.com", 90786543389, 50, "Female", "Noida-6", "DA with GenAI", 69.6)

