#daily planner
homework_time = int(input("Enter homework time in minutes: "))

if homework_time > 60:
    plan = "start homework now"
    print("That is a long homework session.")
else:
    plan = "finish homework quickly"
    print("That is a short homework session.")

free_time = input("Is there free time after homework? yes or no: ")

if free_time == "yes":
    print("Remember to pick a hobby.")

print("===== DAILY PLAN =====")
print(homework_time)
print(plan)
print(free_time)