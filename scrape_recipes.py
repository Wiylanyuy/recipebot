import requests
from bs4 import BeautifulSoup
import os

BASE_URL = "https://kengskitchen.com"
RECIPES_FILE = "cameroonian_recipes.txt"

def scrape_kengs_kitchen():
    print(f"Attempting to scrape recipes from {BASE_URL}...")
    all_recipes_data = []

    try:
        # Fetch the main page or a category page if known
        response = requests.get(BASE_URL)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        soup = BeautifulSoup(response.text, 'html.parser')

        # --- Heuristic for finding recipe links ---
        # This is a guess. You might need to inspect the website's HTML to find the correct selectors.
        # Common patterns: links within specific divs, or links containing certain keywords.
        recipe_links = set()
        for link in soup.find_all('a', href=True):
            href = link['href']
            if '/recipe/' in href or '/recipes/' in href or '/meal/' in href:
                full_url = href if href.startswith('http') else BASE_URL + href
                recipe_links.add(full_url)
        
        print(f"Found {len(recipe_links)} potential recipe links.")

        for recipe_url in list(recipe_links)[:5]: # Limit to first 5 for testing to avoid overwhelming the site
            print(f"Scraping: {recipe_url}")
            try:
                recipe_response = requests.get(recipe_url)
                recipe_response.raise_for_status()
                recipe_soup = BeautifulSoup(recipe_response.text, 'html.parser')

                # --- Heuristic for extracting recipe details ---
                # These are common patterns. You will likely need to adjust these based on actual website structure.
                meal_name = recipe_soup.find('h1') # Often the main heading
                meal_name = meal_name.get_text(strip=True) if meal_name else "Unknown Meal"

                ingredients = []
                # Look for lists (ul/ol) or divs/p tags that might contain ingredients
                for ul in recipe_soup.find_all(['ul', 'ol']):
                    if 'ingredient' in ul.get('class', []) or 'ingredients' in ul.get('class', []):
                        for li in ul.find_all('li'):
                            ingredients.append(li.get_text(strip=True))
                if not ingredients:
                    # Fallback: look for ingredients in p or div tags
                    for tag in recipe_soup.find_all(['p', 'div']):
                        if 'ingredient' in tag.get('class', []) or 'ingredients' in tag.get('class', []):
                            ingredients.append(tag.get_text(strip=True))

                preparation_steps = []
                # Look for lists (ul/ol) or divs/p tags that might contain instructions
                for ol in recipe_soup.find_all(['ul', 'ol']):
                    if 'instruction' in ol.get('class', []) or 'instructions' in ol.get('class', []):
                        for li in ol.find_all('li'):
                            preparation_steps.append(li.get_text(strip=True))
                if not preparation_steps:
                    # Fallback: look for preparation in p or div tags
                    for tag in recipe_soup.find_all(['p', 'div']):
                        if 'instruction' in tag.get('class', []) or 'instructions' in tag.get('class', []):
                            preparation_steps.append(tag.get_text(strip=True))

                if meal_name and (ingredients or preparation_steps):
                    formatted_ingredients = "\n".join([f"- {ing}" for ing in ingredients])
                    formatted_preparation = "\n".join([f"{i+1}. {step}" for i, step in enumerate(preparation_steps)])

                    recipe_entry = f"""
{meal_name}:
Ingredients:
{formatted_ingredients}
Preparation:
{formatted_preparation}
---"""
                    all_recipes_data.append(recipe_entry)

            except requests.exceptions.RequestException as e:
                print(f"Error fetching {recipe_url}: {e}")
            except Exception as e:
                print(f"Error parsing {recipe_url}: {e}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {BASE_URL}: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during scraping: {e}")

    # Append to cameroonian_recipes.txt
    if all_recipes_data:
        with open(RECIPES_FILE, "a", encoding="utf-8") as f:
            for recipe_entry in all_recipes_data:
                f.write(recipe_entry + "\n")
        print(f"Successfully scraped and appended {len(all_recipes_data)} recipes to {RECIPES_FILE}")
    else:
        print("No recipes were scraped.")

if __name__ == "__main__":
    scrape_kengs_kitchen()
