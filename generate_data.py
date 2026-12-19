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


