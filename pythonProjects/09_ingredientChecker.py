#Ingredients Checker

recipe_ingredients ={"flour", "sugar", "butter", "eggs", "milk"}

user_input = input("Enter the ingredients you have (comma-separated): ")
user_ingredients = set(user_input.split(","))

missing_ingredients = recipe_ingredients - user_ingredients
extra_ingredients = user_ingredients - recipe_ingredients

print("\n--- Ingredients Check Results ---")
if missing_ingredients:
    print("your are missing following ingredients: {', '.join(missing_ingredients)}")
    
else:
    print("you jhab")
    print("You have all the ingredients needed for the recipe!")
if extra_ingredients:
    print(f"You have extra ingredients: {', '.join(extra_ingredients)}")    
else:
    print("You have no extra ingredients.") 