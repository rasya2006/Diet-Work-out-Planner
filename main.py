import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store user data
USER_DATA_FILE = "users.json"

# Load user data from JSON file
def load_user_data():
    if os.path.exists(USER_DATA_FILE):
        with open(USER_DATA_FILE, "r") as file:
            return json.load(file)
    return {}

# Save user data to JSON file
def save_user_data():
    with open(USER_DATA_FILE, "w") as file:
        json.dump(user_db, file)

# Simulated database for storing user credentials
user_db = load_user_data()

# Registration Window
def open_registration_window():
    global registration_window, entry_name, entry_password, entry_age

    registration_window = tk.Toplevel()
    registration_window.title("Register")
    registration_window.geometry("300x250")

    tk.Label(registration_window, text="Name:").pack()
    entry_name = tk.Entry(registration_window)
    entry_name.pack()

    tk.Label(registration_window, text="Age (18-70):").pack()
    entry_age = tk.Entry(registration_window)
    entry_age.pack()

    tk.Label(registration_window, text="Password:").pack()
    entry_password = tk.Entry(registration_window, show="*")
    entry_password.pack()

    tk.Button(registration_window, text="Register", command=register).pack(pady=10)

# Function to register new users
def register():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    password = entry_password.get().strip()

    # Age validation
    if not age.isdigit() or not (18 <= int(age) <= 70):
        messagebox.showerror("Registration Error", "Age must be between 18 and 70.")
        return

    # Username and password validation
    if not name or not password:
        messagebox.showerror("Registration Error", "Name and password cannot be empty.")
        return

    if name in user_db:
        messagebox.showerror("Registration Error", "This name is already registered.")
        return

    user_db[name] = {"password": password, "age": int(age)}
    save_user_data()  # Save data to file

    messagebox.showinfo("Registration Successful", f"Account created for {name}!")
    print(f"Registered User: {name}, Age: {age}, Password: {password}")  # Debugging
    registration_window.destroy()

# Function to handle user login
def login(username_entry, password_entry, login_window):
    name = username_entry.get().strip()
    password = password_entry.get().strip()

    if name in user_db and user_db[name]["password"] == password:
        messagebox.showinfo("Login Successful", f"Welcome back, {name}!")
        login_window.destroy()
        open_main_app(name)
    else:
        if name not in user_db:
            messagebox.showerror("Login Failed", "You need to register first.")
            open_registration_window()
        else:
            messagebox.showerror("Login Failed", "Invalid name or password.")

# Main Application Window
def open_main_app(name):
    app = tk.Tk()
    app.title("Diet and Workout Planner")
    app.geometry("500x700")

    age = user_db[name]["age"]
    
    tk.Label(app, text=f"Welcome, {name}!", font=("Arial", 16)).pack()
    tk.Label(app, text=f"Age: {age}").pack()

    tk.Label(app, text="Weight (kg):").pack()
    entry_weight = tk.Entry(app)
    entry_weight.pack()

    tk.Label(app, text="Select Diet Type:").pack()
    diet_var = tk.StringVar(value="Balanced")
    diet_options = ["Vegetarian", "Vegan", "Keto", "Balanced", "Low-Carb"]
    tk.OptionMenu(app, diet_var, *diet_options).pack()

    tk.Label(app, text="Select Fitness Goal:").pack()
    goal_var = tk.StringVar(value="Maintain Weight")
    goal_options = ["Weight Loss", "Muscle Gain", "Maintain Weight"]
    tk.OptionMenu(app, goal_var, *goal_options).pack()

    tk.Button(app, text="Generate Plan", 
              command=lambda: generate_plan(name, entry_weight, diet_var, goal_var)).pack(pady=10)

    result_text = tk.Text(app, height=20, width=50)
    result_text.pack()

    app.mainloop()

# Placeholder for diet and workout recommendation
def generate_plan(name, entry_weight, diet_var, goal_var):
    diet_type = diet_var.get().lower()
    goal = goal_var.get().replace(" ", "_").lower()

    recommendations = recommend_diet(diet_type, goal)
    workout_plan = recommend_workout(goal)

    result_text = f"Here are some {diet_type} diet food recommendations for {goal.replace('_', ' ')}:\n"
    result_text += "\n".join([f"- {food}" for food in recommendations])
    result_text += "\n\nWorkout Plan for {goal.replace('_', ' ')}:\n"
    result_text += "\n".join([f"- {exercise}" for exercise in workout_plan])

    messagebox.showinfo("Diet & Workout Plan", result_text)  # Show the plan in a popup

# Diet Recommendations
def recommend_diet(diet_type, goal):
    recommendations = {
        "vegetarian": {
            "weight_loss": ["Vegetable Stir Fry (low-calorie)", "Quinoa Salad (low-carb)", "Lentil Soup (high fiber)", "Grilled Tofu", "Vegetable Curry"],
            "muscle_gain": ["Lentil Soup (high protein)", "Vegetable Stir Fry with Tofu", "Chickpea Salad", "Veggie Wrap with Hummus", "Grilled Tofu"],
            "maintain_weight": ["Vegetable Stir Fry", "Quinoa Salad", "Lentil Soup", "Grilled Tofu", "Vegetable Curry"]
        },
        "vegan": {
            "weight_loss": ["Vegan Tacos (low-calorie)", "Chickpea Salad", "Vegan Burger (low-fat)", "Tofu Scramble", "Vegan Smoothie"],
            "muscle_gain": ["Vegan Protein Smoothie", "Chickpea Salad", "Lentil Stew", "Tofu Stir Fry", "Vegan Burrito"],
            "maintain_weight": ["Vegan Tacos", "Chickpea Salad", "Vegan Burger", "Tofu Scramble", "Vegan Smoothie"]
        },
        "keto": {
            "weight_loss": ["Grilled Chicken Salad (low-carb)", "Zucchini Noodles with Pesto", "Avocado with Salmon", "Cauliflower Rice", "Egg Salad"],
            "muscle_gain": ["Grilled Chicken with Avocado", "Zucchini Noodles with Chicken", "Egg Salad with Spinach", "Steak with Asparagus", "Salmon with Cauliflower Rice"],
            "maintain_weight": ["Grilled Chicken Salad", "Cauliflower Rice", "Zucchini Noodles", "Avocado with Salmon", "Egg Salad"]
        },
        "balanced": {
            "weight_loss": ["Grilled Chicken with Vegetables", "Brown Rice and Broccoli", "Fruit Salad", "Chicken Stir Fry", "Grilled Fish with Quinoa"],
            "muscle_gain": ["Grilled Chicken with Brown Rice", "Chicken Stir Fry with Veggies", "Grilled Salmon", "Egg Salad with Avocado", "Quinoa and Salmon"],
            "maintain_weight": ["Grilled Chicken with Vegetables", "Brown Rice and Broccoli", "Fruit Salad", "Chicken Stir Fry", "Grilled Fish with Quinoa"]
        },
        "low-carb": {
            "weight_loss": ["Cauliflower Pizza", "Grilled Shrimp with Asparagus", "Zucchini Noodles with Pesto", "Eggplant Lasagna", "Chicken Caesar Salad (without croutons)"],
            "muscle_gain": ["Grilled Shrimp with Veggies", "Eggplant Lasagna", "Zucchini Noodles with Pesto", "Chicken Caesar Salad (without croutons)", "Cauliflower Pizza"],
            "maintain_weight": ["Cauliflower Pizza", "Grilled Shrimp with Asparagus", "Eggplant Lasagna", "Chicken Caesar Salad (without croutons)", "Zucchini Noodles with Pesto"]
        }
    }

    return recommendations.get(diet_type, {}).get(goal, [])

# Workout Recommendations
def recommend_workout(goal):
    workouts = {
        "weight_loss": ["Jump Rope (3x1 min)", "Burpees (3x15)", "Mountain Climbers (3x30 sec)", "High Knees (3x30 sec)", "Squat Jumps (3x20)"],
        "muscle_gain": ["Push-Ups (3x20)", "Dumbbell Bench Press (3x15)", "Pull-Ups (3x8)", "Barbell Squats (3x12)", "Bicep Curls (3x12)"],
        "maintain_weight": ["Plank (3x1 min)", "Lunges (3x20)", "Push-Ups (3x15)", "Jump Squats (3x15)", "Russian Twists (3x30 sec)"]
    }
    return workouts.get(goal, [])

# Login Window
def open_login_window():
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("300x200")

    tk.Label(login_window, text="Name:").pack()
    entry_username = tk.Entry(login_window)
    entry_username.pack()

    tk.Label(login_window, text="Password:").pack()
    entry_password = tk.Entry(login_window, show="*")
    entry_password.pack()

    tk.Button(login_window, text="Login", 
              command=lambda: login(entry_username, entry_password, login_window)).pack(pady=5)
    tk.Button(login_window, text="Register", command=open_registration_window).pack(pady=5)

    login_window.mainloop()

# Start the application
open_login_window()
