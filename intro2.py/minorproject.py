from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# Database setup
engine = create_engine("sqlite:///expenses.db")
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# Expense Model
class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    amount = Column(Float)
    category = Column(String)

# Create table
Base.metadata.create_all(engine)

# Functions
def add_expense():
    title = input("Enter title: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = Expense(title=title, amount=amount, category=category)
    session.add(expense)
    session.commit()
    print("Expense added successfully")

def view_expenses():
    expenses = session.query(Expense).all()
    for e in expenses:
        print(e.id, e.title, e.amount, e.category)

def delete_expense():
    eid = int(input("Enter expense ID to delete: "))
    expense = session.query(Expense).get(eid)
    if expense:
        session.delete(expense)
        session.commit()
        print("Expense deleted")
    else:
        print("Expense not found")

# Menu
while True:
    print("\n1.Add Expense  2.View Expenses  3.Delete Expense  4.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        add_expense()
    elif choice == 2:
        view_expenses()
    elif choice == 3:
        delete_expense()
    elif choice == 4:
        print("Thank you")
        break
    else:
        print("Invalid choice")