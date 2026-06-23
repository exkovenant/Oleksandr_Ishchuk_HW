class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_info(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):

    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department


class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language


manager = Manager("Ash", 1000, "Sales")
developer = Developer("Tom", 2500, "Python")

print(manager.get_info())
print(developer.get_info())

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):

    def __init__(self, name, salary, department):
        super().__init__(name, salary)
        self.department = department


class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language


class TeamLead(Manager, Developer):

    def __init__(
            self,
            name,
            salary,
            department,
            programming_language,
            team_size
    ):
        Employee.__init__(self, name, salary)

        self.department = department
        self.programming_language = programming_language
        self.team_size = team_size


team_lead = TeamLead(
    "Bob",
    5000,
    "Development",
    "Python",
    8
)

print("Name:", team_lead.name)
print("Salary:", team_lead.salary)
print("Department:", team_lead.department)
print("Programming language:", team_lead.programming_language)
print("Team size:", team_lead.team_size)

def test_team_lead_attributes():

    team_lead = TeamLead(
        "Bob",
        5000,
        "Development",
        "Python",
        8
    )

    assert hasattr(team_lead, "name")
    assert hasattr(team_lead, "salary")

    assert hasattr(team_lead, "department")

    assert hasattr(team_lead, "programming_language")

    assert hasattr(team_lead, "team_size")

    assert team_lead.name == "Bob"
    assert team_lead.salary == 5000
    assert team_lead.department == "Development"
    assert team_lead.programming_language == "Python"
    assert team_lead.team_size == 8

    print("Test passed successfully!")



test_team_lead_attributes()