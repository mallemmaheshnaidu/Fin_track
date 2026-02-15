from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import sessionmaker

# Step 1: Create Engine
engine = create_engine("sqlite:///company.db")

# Step 2: Create Base
Base = declarative_base()

# Step 3: Create Table
class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)
    department = Column(String)

# Step 4: Create Table in Database
Base.metadata.create_all(engine)

# Step 5: Create Session
Session = sessionmaker(bind=engine)
session = Session()

# Step 6: Insert Data (Avoid Duplicate IDs)
existing_ids = [e[0] for e in session.query(Employee.id).all()]

if 1 not in existing_ids:
    session.add(Employee(id=1, name="rahul", age=21, department="python"))

if 2 not in existing_ids:
    session.add(Employee(id=2, name="karan", age=22, department="java"))

if 3 not in existing_ids:
    session.add(Employee(id=3, name="rohit", age=23, department="python"))

session.commit()

# Step 7: Display Employees
print("Employee details:")
employees = session.query(Employee).all()
for i in employees:
    print(i.id, i.name, i.age, i.department)

# Step 8: Update
employee_to_update = session.query(Employee).filter_by(id=1).first()
if employee_to_update:
    employee_to_update.name = "Mandy"
    session.commit()

print("\nEmployee details after update:")
employees = session.query(Employee).all()
for i in employees:
    print(i.id, i.name, i.age, i.department)

# Step 9: Delete
emp = session.query(Employee).filter(Employee.id == 1).first()
if emp:
    session.delete(emp)
    session.commit()

print("\nEmployee details after delete:")
employees = session.query(Employee).all()
for i in employees:
    print(i.id, i.name, i.age, i.department)

# Close Session
session.close()
