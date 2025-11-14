
'''
# Example 1 : Manage a To Do list

# Creating todo list to keep track of tasks
todo_list = ["Buy Groceries","Clean the house","Pay the bills"]

#Adding a new task to list
todo_list.append("Schedule meeting")
todo_list.append("Go for a run")

#Removing a completed task from list
todo_list.remove("Clean the house")

#Checking if a task is in list
if "Pay the bills" in todo_list:
    print("Don't forget to pay the bills")
    
print("To Do List remaining tasks:")

for task in todo_list:
    print(f"-{task}")
        
'''






# Example 2 : Organizing Student Grades

# Create a list to store and calculate average grades for students

'''
# Organizing student grades
grades = [85,92,78,90,88]

# Adding a new grade
grades.append(95)

# Calculating the average grade
average_grade = sum(grades) / len(grades)
print(f"Average Grade: {average_grade:.2f}")

# Finding the highest and lowest grades
highest_grade = max(grades)
lowest_grade = min(grades)
print(f"Highest Grade: {highest_grade}")
print(f"Lowest Grade: {lowest_grade}")

'''



# Example 3 : Managing an Inventory

# Use a list to manage inventory items in a store

'''
# Managing an inventory
inventory = ["Apples","Bananas","Oranges","Grapes"]

# Adding a new item
inventory.append("Strawberries")

# Removing an item
inventory.remove("Bananas")

# Checking if an item is in stock
item = "Oranges"
if item in inventory:
    print(f"{item} are in stock.")
else:
    print(f"{item} are out of stock.")    

print("Inventory List:")
for item in inventory:
    print(f"- {item}")
'''


# Collecting User Feedback

# Use a list to collect and analyze user feedback

# Collecting user feedback
feedback = ["Great service!", "Very satisfied", "Could be better", "Excellent experience"]

# Adding new feedback
feedback.append("Not happy with the service")

# Counting specific feedback
positive_feedback_count = sum(1 for comment in feedback if "great" in comment.lower() or "excellent" in comment.lower())
print(f"Positive Feedback Count: {positive_feedback_count}")
# So 1 keeps adding 1 for each comment that contains "great" or "excellent" and finally gives positive feedback count

# Printing all feedback
print("User Feedback:")
for comment in feedback:
    print(f"- {comment}")
