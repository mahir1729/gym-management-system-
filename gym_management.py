import random
echo "# gym-management-system-" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/mahir1729/gym-management-system-.git
git push -u origin main
# PARENT CLASS

class Member:

    def __init__(self, member_id, name, age):
        self.member_id = member_id

        self.name = name
        self.age = age
        self.is_active = True
        self.check_ins = 0
        self.plan = "general"

    def check_in(self):
        if self.is_active:
            self.check_ins += 1
            return f"{self.name} has checked in. Total check-ins: {self.check_ins}"
        else:
            return f"{self.name} is not an active member."

    def calculate_monthly_fee(self):
        if self.plan == "general":
            return 50
        elif self.plan == "premium":
            return 100
        else:
            return 0

    def deactivate(self):
        self.is_active = False
        return f"{self.name} has been deactivated."

    def info(self):
        return (
            f"Member ID: {self.member_id}, "
            f"Name: {self.name}, "
            f"Age: {self.age}, "
            f"Active: {self.is_active}, "
            f"Plan: {self.plan}, "
            f"Check-ins: {self.check_ins}"
        )


# BASIC MEMBER CLASS

class BasicMember(Member):

    def __init__(self, member_id, name, age):
        super().__init__(member_id, name, age)
        self.plan = "general"

    def membership_info(self):
        return f"{self.name} is a basic member with a monthly fee of ${self.calculate_monthly_fee()}"


# PREMIUM MEMBER CLASS

class PremiumMember(Member):

    def __init__(self, member_id, name, age):
        super().__init__(member_id, name, age)
        self.plan = "premium"

    def membership_info(self):
        return f"{self.name} is a premium member with a monthly fee of ${self.calculate_monthly_fee()}"

    def info(self):
        base_info = super().info()
        return f"{base_info}, Premium Benefits: Access to all facilities, Personal trainer sessions"


# STORE MEMBERS

members = {}


# REGISTER NEW MEMBER

def register_newmember(member_id, name, age, plan):

    if member_id in members:
        return f"Member ID {member_id} already exists."

    if plan == "general":
        new_member = BasicMember(member_id, name, age)

    elif plan == "premium":
        new_member = PremiumMember(member_id, name, age)

    else:
        return "Invalid plan type. Choose 'general' or 'premium'."

    members[member_id] = new_member

    return f"New member registered: {new_member.info()}"


# CHECK IN MEMBER

def check_in_member(member_id):

    if member_id not in members:
        return f"Member ID {member_id} does not exist."

    member = members[member_id]

    return member.check_in()


# DEACTIVATE MEMBER

def deactivate_member(member_id):

    if member_id not in members:
        return f"Member ID {member_id} does not exist."

    member = members[member_id]

    return member.deactivate()


# DISPLAY ALL MEMBERS

def display_member():

    if not members:
        return "No members registered."

    member_info = [member.info() for member in members.values()]

    return "\n".join(member_info)

class gym_revenue:
    def total_revenue(self):
        revenue = 0
        for member in members.values():
            revenue += member.calculate_monthly_fee()
        return revenue

# INPUT SECTION

while True:

    print("\n===== GYM MANAGEMENT SYSTEM =====")
    print("1. Register Member")
    print("2. Check In Member")
    print("3. Deactivate Member")
    print("4. Display All Members")
    print("5. Exit")
    print("6. Calculate Total Revenue")
    choice = input("Enter your choice: ")             

    if choice == "1":

        member_id = random.randint(1000, 9999)  # Generate a random member ID
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        plan = input("Enter Plan (general/premium): ").lower() 


        print(register_newmember(member_id, name, age, plan))

    elif choice == "2":

        member_id = int(input("Enter Member ID: "))
        print(check_in_member(member_id))

    elif choice == "3":

        member_id = int(input("Enter Member ID: "))
        print(deactivate_member(member_id))

    elif choice == "4":

        print(display_member())

    elif choice == "5":

        print("Thank you for using Gym Management System!")
        break
    elif choice == "6":
        revenue = gym_revenue()
        print(f"Total Gym Revenue: ${revenue.total_revenue()}")
    else:

        print("Invalid choice. Try again.")