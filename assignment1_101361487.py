# Author: Tan Phat Nguyen
# Assignment: #1


# b variables
# string 
gym_member = "Alex Alliton" 
# float
preferred_weight_kg = 20.5  
# int
highest_reps = 25     
# bool
membership_active = True   
# c Dictionary
workout_stats = {
    "Alex": (30, 45, 20),
    "Jamie": (40, 35, 30),
    "Taylor": (25, 50, 40)
}


# d 
for name, time in list(workout_stats.items()):
    total_time = sum(time)
    workout_stats[f"{name}_Total"] = total_time


# e
workout_list = []

for name in ["Alex", "Jamie", "Taylor"]:
    workout_list.append(list(workout_stats[name]))


# f 
yoga_running = [row[0:2] for row in workout_list]
print("Yoga & Running minutes:", yoga_running)

weightlifting_last_two = [row[2] for row in workout_list[-2:]]
print("Weightlifting (last two friends):", weightlifting_last_two)


# g 
for friend in ["Alex", "Jamie", "Taylor"]:
    total = workout_stats[f"{friend}_Total"]
    if total >= 120:
        print(f"Great job staying active, {friend}!")


# h 
name_finder = input("Enter friend's name: ")

if name_finder in workout_stats:
    yoga, running, weightlifting = workout_stats[name_finder]
    total = workout_stats[f"{name_finder}_Total"]
    
    print(f"{name_finder}'s workout minutes:")
    print("Yoga:", yoga)
    print("Running:", running)
    print("Weightlifting:", weightlifting)
    print("Total:", total)
else:
    print(f"Friend {name_finder} not found in the records.")


# i 
totals = {}

for friend in ["Alex", "Jamie", "Taylor"]:
    totals[friend] = workout_stats[f"{friend}_Total"]

highest_friend = max(totals, key=totals.get)
lowest_friend = min(totals, key=totals.get)

print("Friend with highest total workout minutes:", highest_friend)
print("Friend with lowest total workout minutes:", lowest_friend)
