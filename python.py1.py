'''
Student = {
    "name": "Rahul",
    "age": 21,
    "city": "Delhi",
    "course": "Python"
}

print(Student)
print(Student.keys())
print(Student.values())
print(Student.items())
Student.update({"age": 46,"course":"Django"})

print(Student["name"])
print(Student.get("age"))
print(Student.keys())
print(Student.values())
print(Student.items())
Student["age"]=24
Student.update({
    "age":46,
    "course":"Django"})
Student.pop("city")
Student.popitem()
Student=Student.copy()
print(Student)
'''

'''
Mobile = {
    "brand": "samsung",
    "model": "S24",
    "price": "75000",
    "stock": "20"
}
print(Mobile)
print(Mobile.keys())
print(Mobile.values())
print(Mobile.items())
Mobile.update({"brand": "apple","model":"pro max "})
print(Mobile["model"])
print(Mobile.get("brand"))
print(Mobile.keys())
print(Mobile.values())
print(Mobile.items())
Mobile["model"]= 24
Mobile.update({
    "model":"apple",
    "brand":"Samsung"})
Mobile.pop("brand")
Mobile.popitem()
Mobile=Mobile.copy()
print(Mobile)
'''
'''
contact = {}

while True:
    print("\n---- Contact Book -----")
    print("1. Add contact")
    print("2. View contact")
    print("3. Search contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice here: ")

    # 1. Add contact
    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter phone number: ")
        contact[name] = phone
        print("Contact added successfully")

    # 2. View contact
    elif choice == "2":
        if contact:
            print("\nSaved contacts:")
            for name, phone in contact.items():
                print(name, ":", phone)
        else:
            print("No contact found")

    # 3. Search contact
    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contact:
            print("Phone number:", contact[name])
        else:
            print("Contact not found")

    # 4. Delete contact
    elif choice == "4":
        name = input("Enter the name you want to delete: ")
        if name in contact:
            del contact[name]
            print("Contact deleted successfully")
        else:
            print("Contact not found")

    # 5. Exit
    elif choice == "5":
        print("Thank you for using contact book")
        break

    else:
        print("Invalid choice!! Please try again")
'''


'''
student = {}

while True:
    print("\n---- Student Menu ----")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # 1. Add student
    if choice == "1":
        name = input("Student name: ")
        roll = input("Enter student roll number: ")
        student[name] = roll
        print("Student added successfully")

    # 2. View all students
    elif choice == "2":
        if student:
            print("\nSaved students:")
            for name, roll in student.items():
                print(name, ":", roll)
        else:
            print("No students found")

    # 3. Search student
    elif choice == "3":
        name = input("Enter name to search: ")
        if name in student:
            print("Student found:", student[name])
        else:
            print("Student not found")

    # 4. Delete student
    elif choice == "4":
        name = input("Enter the name you want to delete: ")
        if name in student:
            del student[name]
            print("Student deleted successfully")
        else:
            print("Student not found")

    # 5. Exit
    elif choice == "5":
        print("Thank you for using student menu")
        break

    else:
        print("Invalid choice!! Please try again")
'''
'''
s = "python programming"
print(len(s))
print(s[-1])
print(s[:4])
print(s[7:18])
print(s.lower())
print(s.upper())
print(s)
print(s.strip())
print(s.replace("python","java"))
print(s.find("o"))
word=s.split()
print(word)
a = "abc"
print(a.isalpha())
print(a.isdigit())
b="123"
print(b.isdigit())
print(s.count("p"))   
print(s)
print(s.startswith("py"))
print(s.endswith("ing"))
print(s[::-1])
print(s[0:0:-1])
'''
'''
# Q create a list 
numbers = [10,20,30,40]
#looping through the list
for i in numbers:
    print(i)

'''
'''
fruit = []
print(fruit)
#append is used to add element in last
fruit.append("apple")
print(fruit)
'''
# Q Find the sum of all elements in a list
'''
numbers=[5,10,15]
total = 0
for i in numbers :
    total=total+1
    print(total)
    '''
# Q Reverse a list 
'''
 nums = [1,2,3,4]
reversed_list = nums[::-1]
print(reversed_list)
'''
# Q Remove duplicate element from the list
'''
nums = [1,2,2,3,4,4,5]
unique = []
for i in nums:
 if i not in unique:
  unique.append(i)
  print(unique)
'''
# Tuple
'''
colors=("red","green","blue")
print(colors[1])
print(colors[2])
'''
# conversion of list into a tuple
'''
numbers = [1,2,3,4]
print(type(numbers))
numbers_tuple = tuple(numbers)
print(numbers_tuple)
print(type(numbers_tuple))
'''
# conversion of tuple to list
'''
colors = ("red","green","Blue")
print(type(colors))
colors_list=list(colors)
print(type(colors_list))
'''
#conversion of list into a set
'''
nums=[1,1,2,3,3,4]
nums_set = set(nums)
print(nums_set)
nums_list=list(nums_set)
print(nums_list)
'''
#conversion of dictionary
'''
student = {"name":"karn","age":24}
student_set = set(student)
print(type(student_set))
print(student_set)
'''
#conversion of set into a dictionary
'''
subjects = {"Maths","Science","English"}
subject_dict=dict.fromkeys(subjects,100)
print(subject_dict)
print(type(subject_dict))
'''
# else block
'''
try:
    num=int(input("enter your number:"))
    print(10/num)
except:
    print("error occured")
else:
    print("No error,programrun successfully")
'''
#Finally
'''
try:
    f=open("movies.txt")
except:
    print("finally not found error")
finally:
    print("program finished")
'''
'''
# Custom error
class lowBalanceError(Exception):
    # This line creates a custom exception named lowBalanceError
    # pass is used because class cannot be empty in python
    # we dont need to add any logic inside the class right now
    pass
balance = 500
withdraw = int(input("Enter amount: "))
if withdraw>balance:
    raise lowBalanceError("Insufficient balance")
print("withdraw successfull")
'''
'''
try:
    num = int(input("Enter a number: "))
    print(100 / num)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please enter a valid number")
'''
'''
try:
    try:
        print(1/0)
    finally:
        print("inner finally")
except ZeroDivisionError:
    print("outer exception")
finally:
    print("outer finally")
'''
'''
def test():
    try:
        return 10
    finally:
        return 20
    print(test())
'''
'''
age = int(input("enter ur age:"))
if age>=18:
    print("you are eliguble to vote")
else:
    print("you are not")
'''
# print(True+True+False)
# print("5"+"4")
# print("5"*10)
'''
def change(x):
    x+=10
a=5
change(a)
print(a)
'''
'''
def update(lst):
    lst.append(10)
nums = [1,2,3]
update(nums)
print(nums)
'''
# t=(1,2,3)
# t=t+(4,)
# print(t)
'''
s={1,2,2,3,3}
print(len(s))
i=1
while i<10:
    i*=9
    print(i)
'''
'''
try:
    print("A")
    10/0
    print("B")
except:
    print("C")
print("D")
'''
'''try:
    print(1)
except:
    print(2)
finally:
    print(3)'''

'''nums=[0,1,0,3,12]
result=[]
zero_count=0
for n in nums:
    if n==0:
        zero_count+=1
    else:
        result.append(n)
    for i in range(zero_count):
        result.append(0)
        print(result)'''
'''text = "naman"
left = 0
right=len(text)-1
isPalindrome = True
while left<right:
    if text[left] != text[right]:
        isPalindrome=False
        break
        left+=1
        right-=1
print(is_Palindrome)
'''
#longest word in a sentence
'''sentence = "Python makes problem solving fun"
words = sentence.split()
longest=""
for i in words:
    if len(i)>len(longest):
        longest=i
print(longest)'''

'''def load_high_score():
    try:
        with open("highscore.txt", "r") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score):
    try:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
    except PermissionError:
        print("ERROR: No permission to write highscore.txt")'''


'''def play_quiz():
    questions = [
        "Which planet is known as the Red Planet?",
        "What is the square of 8?"
    ]
    answers = ["Mars", "64"]
    score = 0

    for i in range(len(questions)):
        ans = input(questions[i] + " ")
        if ans == answers[i]:
            score += 1
    return score


def main():
    high_score = load_high_score()
    player_name = input("Enter name: ")

    score = play_quiz()
    print("Score:", score)

    if score > high_score:
        save_high_score(score)
        print("New High Score!")


main()'''

# start
# load the old expenses from the File
# show menu
# 1.Add expense
# 2.view expense
# 3.total expense
# 4.exituser selects one option'function runs
# save Data
# repeat
# load data--> reads old expense from File
# save data--> saves expenses to File
# add expenses--> take new expense
# view expense-->show all expense
# total expense--> calculates total
# main-->control the whole program
''''
class Caar:
    def __init__(self,color,model):
        self.color=color
        self.model=model
c1=Caar("blue",500)
print(c1.color)
print(c1.model)
'''
'''
# Attributes
class Student:
    college_name = "LPU"

    def __init__(self, fullname, marks):
        self.name = fullname
        self.marks = marks

a1 = Student("Mahesh", 1)
a2 = Student("Mahii", 2)

print(a1.name)
print(a2.name)
'''
'''
class Organization:
    companyname = 'info'

    def __init__(self, employee, salary):
        self.employee = employee
        self.salary = salary

o1 = Organization("Mahesh", 50000)

print(o1.companyname)
print(o1.salary)
'''
'''
class Car:
    showroom = "tata"

    def __init__(self, model, price):
        self.model = model
        self.price = price

c1 = Car("nexa", 5000)
c2 = Car("bmw", 20000)

print(c1.model)
print(c2.model)'''
'''
class Company:
    company_name = "Infosys"

    def __init__(self, salary):
        self.salary = salary

emp1 = Company(16000)
emp1.salary = 17000

print(Company.company_name)
print(emp1.salary)
'''
# class Student:
#     total_students = 0   

#     def __init__(self, name):
#         self.name = name
#         Student.total_students += 1 

# s1 = Student("Mahesh")
# s2 = Student("Ravi")

# print(Student.total_students)
# class Student {
#     String name;
#     int marks;

#     // Constructor
#     Student(String name, int marks) {
#         this.name = name;
#         this.marks = marks;
#     }

#     // Method to display details
#     void display() {
#         System.out.println("Name: " + name);
#         System.out.println("Marks: " + marks);
#     }

#     public static void main(String[] args) {
#         // Object creation
#         Student s1 = new Student("Mahesh", 85);
#         s1.display();
#     }
# }

'''
class Human:
    def eat(self):
        print("Human can eat")
class Student(Human):
    def study(self):
        print("Student can study")
s1 = Student()
s1.eat()
s1.study()'''

# class Human:
#     def speak(self):
#         print("Human can speak")
# class dog(Human):
#     def bark(self):
#         print("dog can bark")
# a1 = dog()
# a1.speak()
# a1.bark()

'''class Phone:
    def call(self):
        print("Nokia can call")

class Iphone(Phone):
    def internet(self):
        print("iPhone can use call and internet")

p1 = Iphone()
p1.call()
p1.internet()'''

# class Parent:
#     def work(self):
#         print("I will go to work")
# class Child(Parent):
#     def work(self):
#         print("I will go to school")
# obj=Child()
# obj.work()

'''class Geo1:
    def shape(self):
        print("Circle")
class Geo2(Geo1):
    def shape(self):
        super().shape()
        print("Rectangle")
s1 = Geo2()
s1.shape()'''

# class Teacher:
#     def teaching(self):
#         print("Teacher know how to teach")
# class Coder:
#     def coding(self):
#         print("Coder knows how to code")
# class Student(Teacher,Coder):
#     def all(self):
#         super().teaching()
#         super().coding()
# s1 = Student()
# s1.all()

# class Parent:
#     def __init__(self):
#         self
'''
class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self._balance = balance   # use _balance consistently
    def deposit(self, amount):
        self._balance += amount
        return self._balance
    def withdraw(self, amount):
        if amount <= self._balance:
            self._balance -= amount
            return self._balance
        else:
            return "Insufficient balance"
    def get_balance(self):
        return self._balance
    def calculate_interest(self):
        pass
class SavingAccount(BankAccount):
    def calculate_interest(self):
        interest = self._balance * 0.04
        return interest
class CurrentAccount(BankAccount):
    def calculate_interest(self):
        return 0
class BankApp:
    def __init__(self):
        self.account = None
    def create_account(self, acc_no, name, balance, acc_type):
        if acc_type == "savings":
            self.account = SavingAccount(acc_no, name, balance)
        else:
            self.account = CurrentAccount(acc_no, name, balance)
        return "Account created successfully"
    def deposit_money(self, amount):
        return self.account.deposit(amount)
    def withdraw_money(self, amount):
        return self.account.withdraw(amount)
    def check_balance(self):
        return self.account.get_balance()
    def get_interest(self):
        return self.account.calculate_interest()
app=BankApp()
print(app.create_account(101,"Rahul",10000,"savings"))
print("balance after deposit:",app.deposit_money(2000))
print("balance after withdraw:",app.withdraw_money(2000))
print("current balance:",app.check_balance())
print("Intrest earned:",app.get_interest())'''

class LibraryItem:
    def __init__(self, borrow_days):
        self.borrowDays = borrow_days
    def calculate_charge(self):
        return 0  
    def get_item_type(self):
        return "Library Item"
class Book(LibraryItem):
    def __init__(self, borrow_days):
        super().__init__(borrow_days)
    def calculate_charge(self):
        return self.borrowDays * 10
    def get_item_type(self):
        return "Book"
class Magazine(LibraryItem):
    def __init__(self, borrow_days):
        super().__init__(borrow_days)
    def calculate_charge(self):
        return self.borrowDays * 10
    def get_item_type(self):
        return "Magazine"
item1 = Book(5)
print("Item Type:", item1.get_item_type())
print("Borrow Days:", item1.borrowDays)
print("Borrowing Charge:", item1.calculate_charge())
print()
item2 = Magazine(3)
print("Item Type:", item2.get_item_type())
print("Borrow Days:", item2.borrowDays)
print("Borrowing Charge:", item2.calculate_charge())