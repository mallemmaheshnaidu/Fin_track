from sqlalchemy import create_engine, Column, Integer, String, Float, Date, ForeignKey, text
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime

engine = create_engine("sqlite:///fintrack.db", echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    expenses = relationship("Expense", back_populates="category", cascade="all, delete")

class Expense(Base):
    __tablename__ = "expenses"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    date = Column(Date, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="expenses")

class Subscription(Base):
    __tablename__ = "subscriptions"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    amount = Column(Float)
    next_date = Column(Date)

class Budget(Base):
    __tablename__ = "budgets"
    id = Column(Integer, primary_key=True)
    month = Column(String, unique=True)
    limit = Column(Float)

Base.metadata.create_all(engine)

def add_expense():
    try:
        title = input("Title: ")
        amount = float(input("Amount: "))
        date = datetime.strptime(input("Date (YYYY-MM-DD): "), "%Y-%m-%d").date()
        cat_name = input("Category: ")

        category = session.query(Category).filter_by(name=cat_name).first()
        if not category:
            category = Category(name=cat_name)
            session.add(category)
            session.commit()

        expense = Expense(title=title, amount=amount, date=date, category=category)
        session.add(expense)
        session.commit()
        print("Added Successfully!")

    except Exception as e:
        print("Error:", e)

def view_expenses():
    expenses = session.query(Expense).all()
    if not expenses:
        print("No expenses.")
        return
    for e in expenses:
        print(e.id, e.title, e.amount, e.date, e.category.name)

def delete_expense():
    try:
        expense_id = int(input("Expense ID: "))
        e = session.get(Expense, expense_id)
        if e:
            session.delete(e)
            session.commit()
            print("Deleted Successfully!")
        else:
            print("Expense not found.")
    except:
        print("Invalid ID.")

def menu():
    while True:
        print("\n1.Add 2.View 3.Delete 4.Exit")
        choice = input("Choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
