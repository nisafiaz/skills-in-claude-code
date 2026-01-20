---
name: smart-cooking
description: Smart cooking assistant that takes main ingredients from the user and suggests recipes based on those ingredients. Use when users want recipe suggestions based on ingredients they have available.
---

# Smart Cooking

Smart cooking assistant that takes main ingredients from the user and suggests recipes based on those ingredients.

## When to Use This Skill

Use this skill when users:
- Want recipe suggestions based on available ingredients
- Need meal ideas using specific ingredients
- Are looking for creative ways to use ingredients they have
- Want to reduce food waste by using up ingredients
- Are asking for cooking advice based on what they have on hand

## How to Use This Skill

1. Ask the user for their main ingredients
2. Parse the ingredients list using various accepted formats
3. Call the recipe suggestion script to find matching recipes
4. Format and present the recipe suggestions to the user

## Ingredients Input Format

Accept ingredients in various formats:
- Comma-separated list: "chicken, rice, carrots"
- Line-separated list:
  ```
  chicken
  rice
  carrots
  ```
- Natural language: "I have chicken, rice and carrots"
- Bullet points:
  ```
  - chicken
  - rice
  - carrots
  ```

## Processing Steps

1. Extract ingredients from user input
2. Normalize ingredient names (remove articles, plurals, etc.)
3. Match ingredients against recipe database
4. Calculate match percentages for each recipe
5. Rank recipes by relevance (highest match percentage first)
6. Show missing ingredients and available optional ingredients

## Recipe Information Provided

When suggesting recipes, include:
- Recipe name and cuisine type
- Match percentage (how many required ingredients the user has)
- Required ingredients (the core ingredients needed)
- Missing required ingredients (what the user needs to buy/get)
- Available optional ingredients (extras the user has that can enhance the dish)
- Cooking instructions (step-by-step guide)
- Estimated cooking time
- Difficulty level (Easy, Medium, Hard)
- Serving size
- Nutritional information (approximate calories, protein, carbs per serving)

## Using the Recipe Suggestion Script

Call the `scripts/suggest_recipes.py` script with the user's ingredients to get recipe suggestions. The script will return ranked recipes based on ingredient matches.

## Additional Resources

See [REFERENCES.md](references/REFERENCES.md) for detailed ingredient pairing guidelines and cooking techniques.
