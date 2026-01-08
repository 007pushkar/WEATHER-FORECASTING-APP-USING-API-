import tkinter as tk
from tkinter import messagebox
import requests

# Default to Metric (Celsius)
current_unit = "metric" 

def toggle_units():
    """Switches the unit mode and refreshes the weather."""
    global current_unit
    
    if current_unit == "metric":
        current_unit = "imperial"
        toggle_btn.config(text="Switch to °C") 
    else:
        current_unit = "metric"
        toggle_btn.config(text="Switch to °F") 
        
    # If there is text, refresh immediately
    if city_entry.get():
        get_weather()

def clear_input():
    """Clears the text input field."""
    city_entry.delete(0, tk.END)
    # Optional: Reset focus to the entry box so you can type immediately
    city_entry.focus_set()

def get_weather():
    user_input = city_entry.get().strip()
    
    # ------------------------------------------------
    # PASTE YOUR API KEY HERE
    api_key = "2e975fc11980f5ecf6869a4fdf10c694"
    # ------------------------------------------------
    
    if not user_input:
        messagebox.showwarning("Input Error", "Please enter a City or Zip Code.")
        return

    base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {
        'appid': api_key,
        'units': current_unit
    }
    
    # Check if input is a Zip Code (contains numbers)
    if any(char.isdigit() for char in user_input):
        params['zip'] = user_input
    else:
        params['q'] = user_input

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()

        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        description = data['weather'][0]['description'].capitalize()
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        if current_unit == "metric":
            temp_symbol = "°C"
            wind_symbol = "m/s"
        else:
            temp_symbol = "°F"
            wind_symbol = "mph"

        # Update GUI Labels
        result_label.config(text=f"{city}, {country}")
        temp_label.config(text=f"{temp}{temp_symbol}")
        desc_label.config(text=f"{description}")
        details_label.config(text=f"Humidity: {humidity}% | Wind: {wind_speed} {wind_symbol}")

    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            messagebox.showerror("Not Found", "Location not found.\nTry: City Name or ZipCode,Country")
        elif response.status_code == 401:
            messagebox.showerror("Error", "Invalid API Key.")
        else:
            messagebox.showerror("Error", f"HTTP Error: {err}")
    except Exception as e:
        messagebox.showerror("Error", f"Error: {e}")

# --- GUI SETUP ---
root = tk.Tk()
root.title("Weather App")
root.geometry("360x450") # Made wider for the extra button
root.resizable(False, False)

# Input Section
input_frame = tk.Frame(root, pady=20)
input_frame.pack()

tk.Label(input_frame, text="Enter City OR Zip Code (e.g. 221005,IN)", 
         font=("Helvetica", 9), fg="gray").pack()

city_entry = tk.Entry(input_frame, font=("Helvetica", 14), width=18, justify='center')
city_entry.pack(pady=5)
city_entry.insert(0, "Varanasi") 

# Button Frame
btn_frame = tk.Frame(input_frame)
btn_frame.pack(pady=10)

# 1. Search Button
search_btn = tk.Button(btn_frame, text="Get Weather", font=("Helvetica", 9, "bold"), 
                       command=get_weather, bg="#4CAF50", fg="white", width=11)
search_btn.pack(side=tk.LEFT, padx=3)

# 2. Clear Button (New!)
clear_btn = tk.Button(btn_frame, text="Clear", font=("Helvetica", 9), 
                      command=clear_input, bg="#f44336", fg="white", width=6)
clear_btn.pack(side=tk.LEFT, padx=3)

# 3. Toggle Button
toggle_btn = tk.Button(btn_frame, text="Switch to °F", font=("Helvetica", 9), 
                       command=toggle_units, width=11)
toggle_btn.pack(side=tk.LEFT, padx=3)

# Output Section
result_frame = tk.Frame(root)
result_frame.pack()

result_label = tk.Label(result_frame, text="City, Country", font=("Helvetica", 16, "bold"))
result_label.pack(pady=5)

temp_label = tk.Label(result_frame, text="--", font=("Helvetica", 30, "bold"), fg="#ff5722")
temp_label.pack(pady=5)

desc_label = tk.Label(result_frame, text="Condition", font=("Helvetica", 12))
desc_label.pack()

details_label = tk.Label(result_frame, text="Humidity: -- | Wind: --", font=("Helvetica", 10), fg="gray")
details_label.pack(pady=15)

root.mainloop()