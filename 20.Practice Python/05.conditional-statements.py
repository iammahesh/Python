experience = 8

if experience < 2:
    print("Junior Developer")

elif experience < 5:
    print("Mid-Level Developer")

elif experience < 10:
    print("Senior Developer")

else:
    print("Technical Lead")





purchase_amount = 12000

if purchase_amount >= 20000:
    discount = 20

elif purchase_amount >= 10000:
    discount = 15

elif purchase_amount >= 5000:
    discount = 10

else:
    discount = 0

final_amount = purchase_amount - (
    purchase_amount * discount / 100
)

print("Purchase Amount:", purchase_amount)
print("Discount:", discount, "%")
print("Final Amount:", final_amount)



username = "mahesh"
password = "python123"
role = "admin"

if username == "mahesh":

    if password == "python123":

        if role == "admin":
            print("Admin dashboard")

        else:
            print("User dashboard")

    else:
        print("Invalid password")

else:
    print("Invalid username")
    
    
    
    
age = 30
monthly_salary = 75000
credit_score = 750

if age >= 21:

    if monthly_salary >= 25000:

        if credit_score >= 700:
            print("Loan approved")

        else:
            print("Low credit score")

    else:
        print("Insufficient salary")

else:
    print("Age criteria not satisfied")
    
    
    
    
    
age = 30
salary = 75000
experience = 6

if age >= 21 and salary >= 50000 and experience >= 5:
    print("Eligible for senior position")
else:
    print("Not eligible")
    
    
is_admin = False
is_manager = True
is_supervisor = False

if is_admin or is_manager or is_supervisor:
    print("Access granted")
else:
    print("Access denied")
    
    
    
age = 25
is_employed = True
is_student = False
has_permission = True

if age >= 18 and (is_employed or is_student) and has_permission:
    print("Access granted")
else:
    print("Access denied")
    
    
is_authenticated = True
role = "manager"
is_account_active = True

if (
    is_authenticated
    and is_account_active
    and (role == "admin" or role == "manager")
):
    print("Dashboard access granted")
else:
    print("Access denied")
    
    
    
    
    
    
    
    
    
day = 3

match day:

    case 1:
        print("Monday")

    case 2:
        print("Tuesday")

    case 3:
        print("Wednesday")

    case 4:
        print("Thursday")

    case 5:
        print("Friday")

    case _:
        print("Invalid day")
        
        
day = "Saturday"

match day:

    case "Saturday" | "Sunday":
        print("Weekend")

    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print("Working day")

    case _:
        print("Invalid day")
        
        
        
        
order_status = "shipped"

match order_status:

    case "pending":
        print("Order is waiting for processing")

    case "confirmed":
        print("Order confirmed")

    case "shipped":
        print("Order is on the way")

    case "delivered":
        print("Order delivered successfully")

    case "cancelled":
        print("Order cancelled")

    case _:
        print("Unknown order status")

