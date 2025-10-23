


def spooky_bonus():
    return 50

def haunted_budget (cost_per_ghost, number_of_ghosts):
    total_cost = cost_per_ghost * number_of_ghosts
    bonus = spooky_bonus() #first bug, calling the function to get the bonus value ().
    return total_cost + bonus


cost_per_ghost = 100 #second bug, reverted string to a number/defined directly by removing quotes "100"
number_of_ghosts = 5

if number_of_ghosts > 0:
    total = haunted_budget = haunted_budget(cost_per_ghost, number_of_ghosts) #third bug, added total. Avoid overwriting the function name or use a different variable.
else:
    total = 0 

print(f"Total haunting cost: $" + str{total}) #fourth bug, converted total into a string. 

if total > 500:
    print("Warning: Too many ghosts!") #fifth bug, making sure that comparison is done with a numeric value.
