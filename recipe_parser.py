import os

RECIPES_FILE = "cameroonian_recipes.txt"

def parse_recipes():
    recipes = {}
    if not os.path.exists(RECIPES_FILE):
        print(f"Error: {RECIPES_FILE} not found.")
        return recipes

    try:
        with open(RECIPES_FILE, "r", encoding="utf-8") as f:
            content = f.read()

        # Split content by the recipe separator
        raw_recipes = content.strip().split("---")

        for raw_recipe in raw_recipes:
            raw_recipe = raw_recipe.strip()
            if not raw_recipe:
                continue

            lines = raw_recipe.split('\n')
            meal_name = lines[0].strip().replace(":", "").strip()
            
            if not meal_name:
                continue

            recipe_details = {"ingredients": "", "preparation": ""}
            current_section = ""
            for line in lines[1:]:
                line = line.strip()
                if line.lower().startswith("ingredients:"):
                    current_section = "ingredients"
                    recipe_details["ingredients"] += line[len("ingredients:"):].strip() + "\n"
                elif line.lower().startswith("preparation:"):
                    current_section = "preparation"
                    recipe_details["preparation"] += line[len("preparation:"):].strip() + "\n"
                elif current_section:
                    recipe_details[current_section] += line + "\n"
            
            recipes[meal_name] = {
                "ingredients": recipe_details["ingredients"].strip(),
                "preparation": recipe_details["preparation"].strip()
            }
    except Exception as e:
        print(f"Error parsing recipes file: {e}")
    return recipes

def get_meal_names():
    return list(parse_recipes().keys())

def get_recipe_details(meal_name):
    recipes = parse_recipes()
    return recipes.get(meal_name)

# Example usage (for testing)
if __name__ == "__main__":
    # Create a dummy cameroonian_recipes.txt for testing
    dummy_content = """
Eru: 
Ingredients:
- Eru leaves
- Waterleaf
- Palm oil
- Smoked fish
Preparation:
1. Wash eru leaves and waterleaf.
2. Cook waterleaf until soft.
3. Add eru leaves and palm oil.
4. Stir in smoked fish and spices.
---
Ndole:
Ingredients:
- Bitter leaves
- Peanuts
- Meat/Fish
- Crayfish
Preparation:
1. Boil bitter leaves to remove bitterness.
2. Blend peanuts.
3. Cook meat/fish.
4. Combine all ingredients and simmer.
"""
    with open("cameroonian_recipes.txt", "w", encoding="utf-8") as f:
        f.write(dummy_content)

    meals = get_meal_names()
    print("Available Meals:", meals)

    eru_recipe = get_recipe_details("Eru")
    if eru_recipe:
        print("\nEru Recipe:")
        print("Ingredients:", eru_recipe["ingredients"])
        print("Preparation:", eru_recipe["preparation"])

    ndole_recipe = get_recipe_details("Ndole")
    if ndole_recipe:
        print("\nNdole Recipe:")
        print("Ingredients:", ndole_recipe["ingredients"])
        print("Preparation:", ndole_recipe["preparation"])