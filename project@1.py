from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

# ---------------- DATABASE CONNECTION ----------------
engine = create_engine("sqlite:///libtrack.db")
Base = declarative_base()

SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

# ---------------- TABLES -----------------

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    books = relationship("Book", back_populates="category")

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    author = Column(String)
    category_id = Column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="books")
    borrows = relationship("Borrow", back_populates="book")

class Borrow(Base):
    __tablename__ = "borrows"
    id = Column(Integer, primary_key=True)
    borrow_date = Column(String)
    book_id = Column(Integer, ForeignKey("books.id"))
    book = relationship("Book", back_populates="borrows")

class Limit(Base):
    __tablename__ = "limits"
    id = Column(Integer, primary_key=True)
    month = Column(String)
    max_books = Column(Integer)

# ---------------- CREATE TABLES ----------------
Base.metadata.create_all(engine)

# ---------------- INSERT DATA ----------------

cat1 = Category(name="Programming")
session.add(cat1)
session.commit()

book1 = Book(title="Python Basics", author="Guido", category=cat1)
session.add(book1)
session.commit()

borrow1 = Borrow(borrow_date="2026-02-10", book=book1)
session.add(borrow1)
session.commit()

limit1 = Limit(month="February", max_books=5)
session.add(limit1)
session.commit()

print("\nData Inserted Successfully!")

# ---------------- READ DATA ----------------

print("\nCategories:")
for c in session.query(Category).all():
    print(c.id, c.name)

print("\nBooks:")
for b in session.query(Book).all():
    print(b.id, b.title, b.author, b.category.name)

print("\nBorrows:")
for br in session.query(Borrow).all():
    print(br.id, br.borrow_date, br.book.title)

print("\nLimits:")
for l in session.query(Limit).all():
    print(l.id, l.month, l.max_books)

# ---------------- UPDATE DATA ----------------

book_to_update = session.query(Book).first()
book_to_update.title = "Advanced Python"
session.commit()

print("\nAfter Update:")
for b in session.query(Book).all():
    print(b.id, b.title)

# ---------------- DELETE DATA ----------------

limit_to_delete = session.query(Limit).first()
session.delete(limit_to_delete)
session.commit()

print("\nAfter Delete (Limits Table):")
for l in session.query(Limit).all():
    print(l.id, l.month)

print("\nProgram Finished Successfully!")
