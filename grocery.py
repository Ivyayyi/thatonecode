# GROCERY COST COMPARISON TOOL
print("=== GROCERY COST COMPARISON TOOL ===")


rice_price = 12            # (given)
milk_price = 4             # (given)
fruit_price = 8            # (given)1
number_of_baskets = 2      # (given)
family_members = 4         # (given)

result = (rice_price + milk_price + fruit_price) * number_of_baskets / family_members
cost_per_person=result  


# ---------- PART 2: can the items be shared equally? ----------

total_items = int(input("Enter the total number of items: "))
people = int(input("Enter the number of people: "))

if total_items % people == 0:
    print("The items can be shared equally.")
else:
    leftover = total_items % people
    print(f"The items cannot be shared equally. There are {leftover} items left over.")

# ---------- PART 3: compare with three stores ----------
weekly_average = 72.5     
store_a_average = 70       
store_b_average = 75       
store_c_average = 80     

if weekly_average < store_a_average and weekly_average < store_b_average and weekly_average < store_c_average:
    verdict = "cheaper than all three stores"
elif weekly_average > store_a_average and weekly_average > store_b_average and weekly_average > store_c_average:
    verdict = "more expensive than all three stores"
else:
    verdict = "somewhere in between the three stores"

print("\n=== SUMMARY ===")                                  
print("Weekly average           :", weekly_average)
print("Verdict                  :", verdict)                 