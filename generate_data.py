from database import get_connection
from faker import Faker
import random
from datetime import datetime, date, timedelta

fake = Faker('en-IN')

COURSES = [
    "python", "django", "js", "java", "DS", "DA", "Gen Ai", "Agentic AI",
    "SQl", "MongoDB", "Cassendra", "PHP", ".NET"
]
# print(len(COURSES))

CITIES  = [
    "Delhi",'Noida', "Chennai", "Kanpur", "allahbad", "Luckow", "Heyderabd",
    "Gurgaon", "Jaipur", 'Bareilly', "Rampur", "Moradabad", "Pune" 
]
# print(len(CITIES))
GENDERS = ['Female', "Male", "Other"]


def generate_student_data(total_records = 100000):
    connection = get_connection()
    if not connection:
        print("Db not Connected ...")
        return
    cursor = connection.cursor()
    batch_size = 5000
    query  = """
    INSERT INTO students (
        first_name,
        last_name,
        email,
        phone,
        age,
        gender,
        city,
        course,
        marks,
        enrollment_date
    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""
    inserted = 0
    try:
        for start in range(1, total_records, batch_size):
            current_batch = min(batch_size, total_records-start)
            data = []
            for i in range(current_batch):
                    first_name = fake.first_name()
                    last_name = fake.last_name()
                    email = f'stu_{start+i+1}@gmail.com'
                    phone = fake.numerify("##########")
                    age = random.randint(18, 90)
                    gender = random.choice(GENDERS)
                    city = random.choice(CITIES)
                    course = random.choice(COURSES)
                    marks = round(random.uniform(0, 100), 2)
                    enrollment_date = (
                        date.today() -  timedelta(days=random.randint(0, 1500))
                    )
                    data.append((
                        first_name, 
                        last_name,
                        email,
                        phone,
                        age,
                        gender,
                        city, 
                        course, 
                        marks, 
                        enrollment_date
                    ))
            cursor.executemany(query, data)
            connection.commit()
            inserted += current_batch
            print(f"Total Records inserted : {inserted}/{total_records}")
    except Exception as err:
        connection.rollback()
        print(err)
    finally:
        cursor.close()
        connection.close()

# generate_student_data()



