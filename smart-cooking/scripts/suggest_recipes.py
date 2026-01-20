#!/usr/bin/env python3
"""
Recipe suggestion functionality for the smart cooking skill.
This module contains logic for suggesting recipes based on available ingredients.
"""

import json
from typing import List, Dict, Optional


def suggest_recipes_from_ingredients(ingredients_list: List[str]) -> List[Dict]:
    """
    Suggest recipes based on a list of available ingredients.

    Args:
        ingredients_list (list): List of available ingredients

    Returns:
        list: List of suggested recipes with details
    """
    # Predefined recipe database with ingredient matches
    recipe_database = [
        {
            "name": "Chicken Rice Bowl",
            "required_ingredients": ["chicken", "rice", "carrots", "onions", "garlic"],
            "optional_ingredients": ["soy sauce", "ginger", "broccoli", "bell peppers"],
            "instructions": [
                "Season chicken with salt and pepper",
                "Cook rice according to package directions",
                "Sauté onions and garlic in a pan until fragrant",
                "Add chicken and cook until golden brown",
                "Add carrots and cook for 5 minutes",
                "Combine with cooked rice and serve"
            ],
            "cooking_time": "45 minutes",
            "difficulty": "Easy",
            "servings": 4,
            "cuisine": "Asian Fusion",
            "nutritional_info": {"calories": 450, "protein": "35g", "carbs": "50g"}
        },
        {
            "name": "Vegetable Stir Fry",
            "required_ingredients": ["carrots", "broccoli", "bell peppers", "onions"],
            "optional_ingredients": ["tofu", "chicken", "soy sauce", "ginger", "garlic"],
            "instructions": [
                "Chop all vegetables into bite-sized pieces",
                "Heat oil in a wok or large pan",
                "Add harder vegetables first (carrots, broccoli)",
                "Add softer vegetables (bell peppers, onions)",
                "Stir fry for 5-7 minutes until tender-crisp",
                "Add protein if using and cook through",
                "Season with soy sauce and ginger"
            ],
            "cooking_time": "25 minutes",
            "difficulty": "Easy",
            "servings": 3,
            "cuisine": "Chinese",
            "nutritional_info": {"calories": 200, "protein": "8g", "carbs": "25g"}
        },
        {
            "name": "Creamy Mushroom Soup",
            "required_ingredients": ["mushrooms", "onions", "cream", "butter"],
            "optional_ingredients": ["garlic", "thyme", "chicken broth", "flour"],
            "instructions": [
                "Melt butter in a pot over medium heat",
                "Sauté onions until translucent",
                "Add mushrooms and cook until soft",
                "Sprinkle flour and stir to coat",
                "Slowly add chicken broth, stirring constantly",
                "Simmer for 10 minutes",
                "Blend with immersion blender or in batches",
                "Stir in cream and season to taste"
            ],
            "cooking_time": "35 minutes",
            "difficulty": "Medium",
            "servings": 4,
            "cuisine": "European",
            "nutritional_info": {"calories": 320, "protein": "6g", "carbs": "12g"}
        },
        {
            "name": "Tomato Basil Pasta",
            "required_ingredients": ["tomatoes", "pasta", "basil", "olive oil"],
            "optional_ingredients": ["garlic", "onions", "cheese", "cream"],
            "instructions": [
                "Cook pasta according to package directions",
                "Dice tomatoes and chop basil",
                "Sauté garlic and onions in olive oil",
                "Add tomatoes and simmer until soft",
                "Toss with cooked pasta",
                "Finish with fresh basil and grated cheese"
            ],
            "cooking_time": "30 minutes",
            "difficulty": "Easy",
            "servings": 4,
            "cuisine": "Italian",
            "nutritional_info": {"calories": 400, "protein": "12g", "carbs": "65g"}
        },
        {
            "name": "Beef and Vegetable Stew",
            "required_ingredients": ["beef", "potatoes", "carrots", "onions"],
            "optional_ingredients": ["celery", "tomatoes", "beef broth", "herbs"],
            "instructions": [
                "Brown beef cubes in a heavy pot",
                "Add onions and cook until soft",
                "Add remaining vegetables",
                "Pour in enough broth to cover ingredients",
                "Add herbs and seasonings",
                "Simmer covered for 1.5-2 hours until tender"
            ],
            "cooking_time": "2.5 hours",
            "difficulty": "Medium",
            "servings": 6,
            "cuisine": "American",
            "nutritional_info": {"calories": 380, "protein": "28g", "carbs": "25g"}
        }
    ]

    # Find recipes that match the user's ingredients
    matched_recipes = []

    for recipe in recipe_database:
        # Count how many required ingredients the user has
        user_has_required = sum(1 for ing in recipe["required_ingredients"] if ing.lower() in [i.lower() for i in ingredients_list])

        # Calculate match percentage for required ingredients
        required_match_percentage = user_has_required / len(recipe["required_ingredients"])

        # If user has at least 70% of required ingredients, include the recipe
        if required_match_percentage >= 0.7:
            # Calculate which ingredients the user is missing
            missing_ingredients = [ing for ing in recipe["required_ingredients"] if ing.lower() not in [i.lower() for i in ingredients_list]]

            # Calculate which optional ingredients the user has
            available_optionals = [ing for ing in recipe["optional_ingredients"] if ing.lower() in [i.lower() for i in ingredients_list]]

            # Create recipe suggestion with additional details
            recipe_suggestion = recipe.copy()
            recipe_suggestion["match_percentage"] = round(required_match_percentage * 100, 1)
            recipe_suggestion["missing_ingredients"] = missing_ingredients
            recipe_suggestion["available_optional_ingredients"] = available_optionals

            matched_recipes.append(recipe_suggestion)

    # Sort recipes by match percentage (best matches first)
    matched_recipes.sort(key=lambda x: x["match_percentage"], reverse=True)

    return matched_recipes


def format_recipe_output(recipes: List[Dict]) -> str:
    """
    Format the recipe suggestions for display to the user.

    Args:
        recipes: List of recipe dictionaries

    Returns:
        Formatted string with recipe suggestions
    """
    if not recipes:
        return "I couldn't find any recipes that match your ingredients. Try adding more ingredients for better results."

    output = f"I found {len(recipes)} recipe(s) that match your ingredients:\n\n"

    for i, recipe in enumerate(recipes, 1):
        output += f"{i}. **{recipe['name']}** ({recipe['cuisine']})\n"
        output += f"   Difficulty: {recipe['difficulty']} | Time: {recipe['cooking_time']} | Serves: {recipe['servings']}\n"
        output += f"   Match: {recipe['match_percentage']}% of required ingredients available\n"

        if recipe['missing_ingredients']:
            output += f"   Missing required ingredients: {', '.join(recipe['missing_ingredients'])}\n"

        if recipe['available_optional_ingredients']:
            output += f"   Available optional ingredients: {', '.join(recipe['available_optional_ingredients'])}\n"

        output += f"   Ingredients: {', '.join(recipe['required_ingredients'])}\n"
        output += "   Instructions:\n"
        for j, instruction in enumerate(recipe['instructions'], 1):
            output += f"     {j}. {instruction}\n"

        if 'nutritional_info' in recipe:
            nutrition = recipe['nutritional_info']
            output += f"   Nutrition (per serving): ~{nutrition['calories']} cal, {nutrition['protein']} protein, {nutrition['carbs']} carbs\n"

        output += "\n"

    return output


if __name__ == "__main__":
    # Example usage - using ingredients that will match a recipe
    ingredients = ["chicken", "rice", "carrots", "onions", "garlic"]
    recipes = suggest_recipes_from_ingredients(ingredients)
    formatted_output = format_recipe_output(recipes)
    print(formatted_output)

    print("\n" + "="*50 + "\n")

    # Another example with vegetable ingredients
    ingredients2 = ["carrots", "broccoli", "bell peppers", "onions"]
    recipes2 = suggest_recipes_from_ingredients(ingredients2)
    formatted_output2 = format_recipe_output(recipes2)
    print("Second test with vegetables:\n")
    print(formatted_output2)
