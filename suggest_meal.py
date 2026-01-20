#!/usr/bin/env python3
import sys
import os
sys.path.append('./smart-cooking')

# Import the functions from the script
import importlib.util
spec = importlib.util.spec_from_file_location("suggest_recipes", "./smart-cooking/scripts/suggest_recipes.py")
suggest_recipes_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(suggest_recipes_module)

suggest_recipes_from_ingredients = suggest_recipes_module.suggest_recipes_from_ingredients
format_recipe_output = suggest_recipes_module.format_recipe_output

# Your ingredients
ingredients = ["chicken", "potatoes", "rice"]

# Get recipe suggestions
recipes = suggest_recipes_from_ingredients(ingredients)
formatted_output = format_recipe_output(recipes)

print(formatted_output)