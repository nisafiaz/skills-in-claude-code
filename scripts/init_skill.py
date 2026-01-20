#!/usr/bin/env python3
import os
import sys
import argparse
from pathlib import Path

def init_skill(skill_name, output_path):
    """Initialize a new skill with the required structure."""
    skill_dir = Path(output_path) / skill_name

    # Create the main skill directory
    skill_dir.mkdir(parents=True, exist_ok=True)

    # Create the resource directories
    (skill_dir / "scripts").mkdir(exist_ok=True)
    (skill_dir / "references").mkdir(exist_ok=True)
    (skill_dir / "assets").mkdir(exist_ok=True)

    # Create the main SKILL.md file
    skill_md_content = f"""---
name: {skill_name}
description: Smart cooking assistant that takes main ingredients from the user and suggests recipes based on those ingredients. Use when users want recipe suggestions based on ingredients they have available.
---

# {skill_name.title()}

Smart cooking assistant that takes main ingredients from the user and suggests recipes based on those ingredients.

## When to Use This Skill

Use this skill when users:
- Want recipe suggestions based on available ingredients
- Need meal ideas using specific ingredients
- Are looking for creative ways to use ingredients they have
- Want to reduce food waste by using up ingredients

## How to Use This Skill

1. Ask the user for their main ingredients
2. Process the ingredients to suggest appropriate recipes
3. Provide recipe details including ingredients, instructions, and cooking tips

## Ingredients Input Format

Accept ingredients in various formats:
- Comma-separated list: "chicken, rice, carrots"
- Line-separated list: "chicken\\nrice\\ncarrots"
- Natural language: "I have chicken, rice and carrots"

## Recipe Suggestions

When suggesting recipes, include:
- Recipe name
- Required ingredients (highlighting user's ingredients)
- Cooking instructions
- Estimated cooking time
- Difficulty level
- Serving size
- Nutritional information (if available)

## Additional Resources

See [REFERENCES.md](references/REFERENCES.md) for detailed ingredient pairing guidelines and cooking techniques.
"""

    with open(skill_dir / "SKILL.md", 'w') as f:
        f.write(skill_md_content)

    # Create example script
    example_script_content = '''#!/usr/bin/env python3
"""
Example script for recipe suggestion functionality.
This would contain the actual logic for suggesting recipes based on ingredients.
"""

def suggest_recipes_from_ingredients(ingredients_list):
    """
    Suggest recipes based on a list of available ingredients.

    Args:
        ingredients_list (list): List of available ingredients

    Returns:
        list: List of suggested recipes with details
    """
    # This is where the recipe suggestion logic would go
    # For now, returning placeholder data
    recipes = []

    # Example recipe structure
    example_recipe = {
        "name": "Example Recipe",
        "ingredients": ingredients_list,
        "instructions": ["Step 1", "Step 2"],
        "cooking_time": "30 minutes",
        "difficulty": "Easy",
        "servings": 4
    }

    recipes.append(example_recipe)
    return recipes

if __name__ == "__main__":
    # Example usage
    ingredients = ["chicken", "rice", "carrots"]
    recipes = suggest_recipes_from_ingredients(ingredients)
    print(f"Suggested recipes for {', '.join(ingredients)}:")
    for recipe in recipes:
        print(f"- {recipe['name']}")
'''

    with open(skill_dir / "scripts" / "suggest_recipes.py", 'w') as f:
        f.write(example_script_content)

    # Create references file
    references_content = """# Ingredient Pairing Guidelines

## Common Ingredient Combinations

### Proteins
- Chicken pairs well with: herbs, garlic, lemon, mushrooms, tomatoes
- Beef pairs well with: onions, potatoes, carrots, red wine, rosemary
- Fish pairs well with: dill, lemon, butter, capers, white wine

### Vegetables
- Tomatoes pair well with: basil, mozzarella, olive oil, garlic
- Mushrooms pair well with: thyme, garlic, cream, wine, herbs
- Spinach pairs well with: cheese, nuts, citrus, eggs

## Cooking Techniques by Ingredient

### Proteins
- Chicken: grilling, roasting, sautéing, braising
- Beef: searing, slow cooking, roasting, stewing
- Fish: baking, poaching, grilling, pan-searing

### Vegetables
- Root vegetables: roasting, mashing, braising
- Leafy greens: sautéing, steaming, raw preparations
- Squash: roasting, stuffing, pureeing

## Dietary Considerations

### Vegetarian Substitutions
- Replace meat with: beans, lentils, tofu, tempeh
- Replace dairy with: plant-based alternatives

### Allergen-Friendly Options
- Gluten-free: rice, quinoa, corn, gluten-free pasta
- Dairy-free: coconut milk, almond milk, olive oil
"""

    with open(skill_dir / "references" / "REFERENCES.md", 'w') as f:
        f.write(references_content)

    # Make script executable
    os.chmod(skill_dir / "scripts" / "suggest_recipes.py", 0o755)

    print(f"Skill '{skill_name}' initialized at {skill_dir}")

def main():
    parser = argparse.ArgumentParser(description="Initialize a new skill")
    parser.add_argument("skill_name", help="Name of the skill to create")
    parser.add_argument("--path", default=".", help="Path where the skill should be created (default: current directory)")

    args = parser.parse_args()

    init_skill(args.skill_name, args.path)
    print(f"Skill '{args.skill_name}' has been created successfully!")

if __name__ == "__main__":
    main()