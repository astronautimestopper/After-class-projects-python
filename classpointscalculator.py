#class points calculator
team1 = 200
team2 = 39
team3 = 149
team4 = 111
team5 = 800
 

total = team1 + team2 + team3 + team4 + team5
average = total / 5
 
print("Total points:", total)
print("Average per team:", average)
 

stars_per_point = 2
reward_stars = total * stars_per_point
print("Total stars:", reward_stars)


boxes = reward_stars // 25
leftover = reward_stars % 25
 
print("Full boxes packed:", boxes)
print("Leftover stars:", leftover)
 

last_week = 500
 
print("Better than last week? :", total > last_week)
print("Equal results?     :", total == last_week)
print("Worse results?      :", total <= last_week)
 

total += 30
print("After bonus points :", total)

total -= 15
print("After missed tasks :", total)

 
reward_stars = total * stars_per_point
boxes = reward_stars // 25
 
print("Final boxes packed :", boxes)
