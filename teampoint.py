# 
team1 = 120
team2 = 85
team3 = 150
team4 = 95
team5 = 110

total   = team1 + team2 + team3 + team4 + team5
average = total / 5

print("Total ponts     :", total, "points")
print("Average per team  :", average, "points")


reward_stars = 15
reward = total * reward_stars
print("Total reward     : ", reward, "stars")


boxes     = total // 25
leftover = total % 25

print("Full boxes packed   :", boxes)
print("Leftover rewards     :", leftover, "stars")

last_year = 600
print("Better than last year?  :", total > last_year)
print("Same as last year?      :", total == last_year)
print("At least as good?       :", total >= last_year)



total += 30
print("After bonus points   :", total, "points")

total -= 15
print("After points reserved :", total, "points")


boxes = total // 25
print("Final boxes packed  :", boxes)
