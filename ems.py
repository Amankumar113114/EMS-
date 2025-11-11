employees={
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Aman', 'age': 30, 'department': 'IT', 'salary': 60000},
    103: {'name': 'sahil', 'age': 25, 'department': 'Finance', 'salary': 55000},
    104: {'name': 'balaji', 'age': 28, 'department': 'Marketing', 'salary': 45000},
    105: {'name': 'Riya', 'age': 26, 'department': 'IT', 'salary': 70000},
    106: {'name': 'kanchan', 'age': 29, 'department': 'HR', 'salary': 48000},
    107: {'name': 'Arpita', 'age': 31, 'department': 'Finance', 'salary': 52000},
    108: {'name': 'Aarushi', 'age': 27, 'department': 'Marketing', 'salary': 46000},
    109: {'name': 'Neha', 'age': 24, 'department': 'IT', 'salary': 58000},
    110: {'name': 'Rohit', 'age': 32, 'department': 'HR', 'salary': 49000}
}
def add_employee():
    emp_id=int(input("enter employee id :"))
    if emp_id in employees:
        print("employee id already exists")
        return
    name=input("enter name :")
    age=int(input("enter age :"))
    department=input("enter department :")
    salary=int(input("enter salary :"))
    employees[emp_id]={'name':name,'age':age,'department':department,'salary':salary}
    print("employee added sucessfully")
def view_all_employees():
    if not employees:
        print("no employees found")
        return
    else:
        for emp_id,details in employees.items():
            print(f"employee id :{emp_id}")
            for key,value in details.items():
                print(f"  {key}:{value}")
            print("-"*30)
def search_employee():
    emp_id=int(input("enter employee id to search :"))
    if emp_id in employees:
        details=employees[emp_id]
        print(f"employee id :{emp_id}")
        for key,value in details.items():
            print(f"  {key}:{value}")
    else:
        print("employee not found")
                    
while True:
    print("1:add employee")
    print("2:view all employees")
    print("3:search for employee")
    print("4:exit")
    choice=input("enter your choice :")
    if choice=="1":
        add_employee()
    elif choice=="2":
        view_all_employees()
    elif choice=="3":
        search_employee()
    elif choice=="4":
        print("thank you")
        break
    else:
        print("invalid choice")
