

# Import GUI library
import tkinter as tk

# Import message boxes for showing errors or alerts
from tkinter import messagebox

# Import library to send requests to websites
import requests

# Import CSV library to store weather data
import csv

# Import date and time module
from datetime import datetime


# File where previous weather searches will be stored
file_name = "weather_history.csv"


# Function to get weather information
def get_weather():

    # Get city name entered by user
    city = city_entry.get()

    # Check if user entered a city
    if city == "":
        messagebox.showerror("Error", "Please enter a city name or area to retreive its live weather information")
        return

    # Weather website API link
    url = f"https://wttr.in/{city}?format=j1"

    try:

        # Send request to weather website
        response = requests.get(url)

        # Convert website data into JSON format
        data = response.json()

        # Extract temperature from data
        temp = data["current_condition"][0]["temp_C"]

        # Extract humidity value
        humidity = data["current_condition"][0]["humidity"]

        # Extract wind speed
        wind = data["current_condition"][0]["windspeedKmph"]

        # Extract weather condition (cloudy, sunny etc)
        condition = data["current_condition"][0]["weatherDesc"][0]["value"]

        # Format weather result text
        result = f"""
City: {city}

Temperature: {temp} °C
Humidity: {humidity} %

Wind Speed: {wind} km/h
Condition: {condition}
"""

        # Display weather result on screen
        result_label.config(text=result)

        # Save weather result into file
        save_weather(city, temp, humidity, wind, condition)

    except:
        # Show error if weather cannot be fetched
        messagebox.showerror("Error", "Unable to fetch weather")


# Function to save weather data in CSV file
def save_weather(city, temp, humidity, wind, condition):

    # Get current date and time
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    # Open CSV file in append mode
    with open(file_name, "a", newline="") as file:

        # Create CSV writer
        writer = csv.writer(file)

        # Write weather data into file
        writer.writerow([date, city, temp, humidity, wind, condition])


# Function to show previous searches
def show_history():

    try:

        # Open history file
        with open(file_name, "r") as file:

            # Read file content
            history = file.read()

        # Create new window for history
        history_window = tk.Toplevel(root)

        # Title of history window
        history_window.title("Previous Searches")

        # Set window size
        history_window.geometry("500x300")

        # Text box to display history
        text = tk.Text(history_window, font=("Arial", 11))

        # Make text box fill window
        text.pack(fill="both", expand=True)

        # Insert history text
        text.insert(tk.END, history)

    except:
        # If no history exists
        messagebox.showinfo("Info", "No previous searches found")


# Create main application window
root = tk.Tk()

# Set title of window
root.title("Live Weather Information ")

# Set window size
root.geometry("500x500")

# Set background color
root.configure(bg="#1e1e2f")


# Title label at top of application
title = tk.Label(
    root,
    text="Weather Information Scraper",
    font=("Helvetica", 18, "bold"),
    fg="white",
    bg="#1e1e2f"
)

# Display title
title.pack(pady=20)


# Frame to hold input field
input_frame = tk.Frame(root, bg="#1e1e2f")

# Display frame
input_frame.pack(pady=10)


# Label asking user to enter city
city_label = tk.Label(
    input_frame,
    text="Enter City:",
    font=("Arial", 12),
    fg="white",
    bg="#1e1e2f"
)

# Place label in grid
city_label.grid(row=0, column=0, padx=5)


# Text box where user enters city
city_entry = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 12)
)

# Place entry field
city_entry.grid(row=0, column=1, padx=5)


# Frame for buttons
button_frame = tk.Frame(root, bg="#1e1e2f")

# Display frame
button_frame.pack(pady=15)


# Button to fetch weather
search_btn = tk.Button(
    button_frame,
    text="Get Weather",
    font=("Arial", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    command=get_weather
)

# Place button
search_btn.grid(row=0, column=0, padx=10)


# Button to show history
history_btn = tk.Button(
    button_frame,
    text="Search History",
    font=("Arial", 11, "bold"),
    bg="#2196F3",
    fg="white",
    width=15,
    command=show_history
)

# Place button
history_btn.grid(row=0, column=1, padx=10)


# Label where weather result will appear
result_label = tk.Label(
    root,
    text="Weather results will appear here",
    font=("Arial", 12),
    fg="white",
    bg="#1e1e2f",
    justify="left"
)

# Display result label
result_label.pack(pady=30)


# Start the GUI application
root.mainloop()