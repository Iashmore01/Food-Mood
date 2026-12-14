#Name:Imani Ashmore
#Date: Novemeber 19,2026
# ============================================================
# PROJECT: Food Mood Generator
# ============================================================
#
# PURPOSE:
# The Food Mood Generator is a beginner-friendly Python
# program that helps users decide what to eat based on
# their flavor preferences. The program takes the user's
# selected flavor mood and recommends a corresponding
# cuisine and a specific meal.
#
# ============================================================
# AI ASSISTANCE AND DEVELOPMENT DOCUMENTATION
# ============================================================
#
# AI TOOL USED:
# ChatGPT
#
# HOW AI WAS USED:
# I used ChatGPT throughout the development of this project
# as a brainstorming, learning, and troubleshooting resource.
# Rather than asking AI to create the entire program, I
# developed the program in stages and used AI to understand
# Python concepts and resolve coding issues.
#
# DEVELOPMENT PROCESS:
#
# 1. PROJECT BRAINSTORMING:
# I initially discussed ideas for a beginner-friendly Python
# project with ChatGPT. I decided to create a Food Mood
# Generator that would help users decide what to eat based
# on their flavor preferences.
#
# 2. CREATING VARIABLES AND OPTIONS:
# I learned how to organize food and flavor choices using
# Python tuples. I initially had difficulty assigning
# multiple flavor options because I was repeatedly
# overwriting the same variable. ChatGPT explained that
# multiple options needed to be stored together in one tuple.
#
# 3. USING DICTIONARIES:
# I used ChatGPT to understand how Python dictionaries
# store information using key-value pairs. I applied this
# concept to connect flavor preferences with cuisines.
#
# 4. TROUBLESHOOTING:
# During development, I encountered a KeyError when entering
# a flavor preference. ChatGPT helped me understand that
# Python is case-sensitive and that using .lower() on user
# input changes the capitalization. I corrected the
# dictionary keys so they matched the lowercase input.
#
# 5. IMPROVING RECOMMENDATIONS:
# I decided to expand the original cuisine recommendation
# into a specific meal recommendation. With guidance from
# ChatGPT, I learned how to store tuples inside dictionary
# values and use indexing to retrieve individual items.
# This allowed the program to retrieve both a cuisine and
# a specific dish from one dictionary lookup.
#
# 6. PERSONALIZING OUTPUT:
# I learned how to use Python f-strings to insert variable
# values into a sentence. This allowed me to make the
# recommendation sound more conversational and personalized.
#
# MY CONTRIBUTIONS AND LEARNING:
# I made the project decisions, selected the flavor and
# cuisine combinations, wrote and revised the code, and
# tested the program while developing it. I used AI
# explanations to understand errors and learn how different
# Python concepts work together.
# ============================================================



print("=======================================")
print("Welcome to the Food Mood Generator!")
print("=======================================")

# Create food and flavor options
food_options = (
    "Indian food",
    "Mediterranean food",
    "Italian food",
    "Mexican food",
    "Southern American food"
)

flavor_options = (
    "Spicy",
    "Savory",
    "Rich",
    "Tangy",
    "Comforting"
)

# Create a dictionary connecting flavors to cuisines
flavor_to_cuisine = {
    "spicy": "Indian food",
    "savory": "Mediterranean food",
    "rich": "Italian food",
    "tangy": "Mexican food",
    "comforting": "Southern American food"
}

flavor_to_food_to_meal = {
    "spicy": ("Indian food", "Chicken Tikka Masala"),
    "savory": ("Mediterranean food", "Greek Chicken Bowl"),
    "rich": ("Italian food", "Creamy Tuscan Chicken"),
    "tangy": ("Mexican food", "Chicken Tacos"),
    "comforting": ("Southern American food", "Chicken and Waffles")
}   
# Ask users to enter their flavor mood
print("What flavor mood are you in?")
print("Choose from: Spicy, Savory, Rich, Tangy, Comforting")

flavor_mood = input().lower()

# Find and display the matching cuisine
if flavor_mood in flavor_to_food_to_meal:
    print(f"You should get {flavor_to_food_to_meal[flavor_mood][0]}, order {flavor_to_food_to_meal[flavor_mood][1]}!")
else:
    print("Oops! That's not an available flavor mood. Please try again!")
