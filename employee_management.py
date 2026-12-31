class Employee:
    def __init__(self,ID,name,department,salary):
        self.ID=ID
        self.name=name
        self.department=department
        self.__salary=salary

    def display(self):
        print("ID:",self.ID)
        print("name:",self.name)
        print("department:",self.department)
        print("salary:",self.__salary)

    def update_info(self,new_name,new_salary,new_ID,new_department):
        self.name=new_name
        self.salary=new_salary
        self.ID=new_ID
        self.department=new_department

    def annual_salary(self):
        new_salary=self.salary*12
        print("new salary:",new_salary)

    def display_department(self):
        print("Department:",self.department)

    def set_salary(self,new_salary): #setter method
        if new_salary>=0:
            self.__salary=new_salary
            print("Salary update successfully")
        else:
            print("Invalid salary.Negative values are not allowed.")

class Developer(Employee):
    def __init__(self,ID,name,department,salary,programming_language,project_name):
        super().__init__(ID,name,department,salary)
        self.programming_language=programming_language
        self.project_name=project_name

class Tester(Employee):
    def __init__(self,ID,name,department,salary,testing_tool,testing_type):
        super().__init__(ID,name,department,salary)
        self.testing_tool=testing_tool
        self.testing_type=testing_type

class Manager(Employee):
    def __init__(self,ID,name,department,salary,team_size,project_name):
        super().__init__(ID,name,department,salary)
        self.team_size=team_size
        self.project_name=project_name

d1 = Developer(101,"Bindu","IT",35000,"python","Jobconnect")
print(d1.programming_language)
print(d1.project_name)

t1 = Tester(102, "Datta", "Testing", 35000,"Selenium", "Automation")
print(t1.testing_tool)
print(t1.testing_type)

m1 = Manager(103, "Mahi", "Management", 60000, 10, "JobConnect")
print(m1.team_size)
print(m1.project_name)

e1=Employee(101,"vaishnavi","IT",30000)
e1.update_info("datta",40000,102,"BDA")
e1.annual_salary()
e1.set_salary(20000)
e1.display()