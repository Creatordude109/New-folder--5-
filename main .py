print("Bus Fare Calculator")

print("Enter distance in km:")

distance = float(input())
print("Enter age:")
age = int(input())

print("Student? (yes/no):")
student = input().strip().lower() == "yes"
fare = 5.0

if distance > 5:


    fare += (distance - 5) * 1.5

if age < 18 or age > 60:

    fare *= 0.8

if student:

    fare *= 0.9

fare = round(fare, 2)
print("Your bus fare is: $", fare)
print("Fare summary:")
print("- Base fare: $5")
print("- Distance charge: $", round(max(0, distance - 5) * 1.5, 2))


if age < 18 or age > 60:

    print("- Senior/Child discount applied")

if student:
    print("- Student discount applied")

print("Thank you for traveling with us!")
print("Have a safe journey!")
print("Travel details:")
print("Distance:", distance, "km")
print("Age:", age)
print("Student:", student)
print("Enjoy the ride!")
print("Route type:")
print("City bus")
print("Standard service")
print("Please tap your card.")