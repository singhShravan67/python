import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import io
from datetime import datetime
import tkintermapview

# --- API CONFIG ---
API_KEY = "4a2b1987b4ef2f196b0b222514ae5f86"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

# --- FUNCTIONS ---
def get_weather():
    city = city_entry.get()
    if city.strip() == "":
        messagebox.showerror("Error", "Please enter a city name!")
        return

    url = BASE_URL + "appid=" + API_KEY + "&q=" + city + "&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") == 200:
        weather = data["main"]
        temp = weather["temp"]
        feels_like = weather["feels_like"]
        pressure = weather["pressure"]
        humidity = weather["humidity"]

        wind_speed = data["wind"]["speed"]
        weather_desc = data["weather"][0]["description"].title()
        icon_code = data["weather"][0]["icon"]

        timezone_offset = data["timezone"]
        sunrise = datetime.utcfromtimestamp(data["sys"]["sunrise"] + timezone_offset).strftime("%H:%M:%S")
        sunset = datetime.utcfromtimestamp(data["sys"]["sunset"] + timezone_offset).strftime("%H:%M:%S")

        result = (
            f"🌍 City: {city.title()}\n"
            f"🌡 Temp: {temp}°C (Feels {feels_like}°C)\n"
            f"💧 Humidity: {humidity}%\n"
            f"⚡ Pressure: {pressure} hPa\n"
            f"🌬 Wind: {wind_speed} m/s\n"
            f"☁ Condition: {weather_desc}\n"
            f"🌄 Sunrise: {sunrise}\n"
            f"🌅 Sunset: {sunset}"
        )
        result_label.config(text=result)

        # Weather Icon
        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_data = Image.open(io.BytesIO(icon_response.content))
        icon_img = ImageTk.PhotoImage(icon_data)
        weather_icon_label.config(image=icon_img)
        weather_icon_label.image = icon_img

        # Show city on map
        lat = data["coord"]["lat"]
        lon = data["coord"]["lon"]
        map_widget.set_position(lat, lon)
        map_widget.set_marker(lat, lon, text=city.title())
        map_widget.set_zoom(8)

    else:
        messagebox.showerror("Error", "❌ City Not Found!")

def clear_weather():
    city_entry.delete(0, tk.END)
    result_label.config(text="")
    weather_icon_label.config(image="")
    map_widget.set_position(20.5937, 78.9629)  # Reset to India center
    map_widget.set_zoom(4)

# --- GUI ---
root = tk.Tk()
root.title("🌦 Advanced Weather App with Map")
root.geometry("700x700")
root.config(bg="#34495e")

# Heading
title = tk.Label(root, text="🌍 Weather Dashboard", font=("Arial Rounded MT Bold", 22, "bold"), fg="white", bg="#34495e")
title.pack(pady=10)

# City Entry
city_entry = tk.Entry(root, font=("Arial", 16), width=25, bd=2, relief="solid", justify="center")
city_entry.pack(pady=10)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#34495e")
btn_frame.pack(pady=5)

search_btn = tk.Button(btn_frame, text="🔍 Check Weather", font=("Arial", 12, "bold"),
                       bg="#1abc9c", fg="white", bd=0, relief="flat",
                       activebackground="#16a085", activeforeground="white",
                       width=15, command=get_weather)
search_btn.grid(row=0, column=0, padx=5)

clear_btn = tk.Button(btn_frame, text="❌ Clear", font=("Arial", 12, "bold"),
                      bg="#e74c3c", fg="white", bd=0, relief="flat",
                      activebackground="#c0392b", activeforeground="white",
                      width=10, command=clear_weather)
clear_btn.grid(row=0, column=1, padx=5)

# Weather Icon
weather_icon_label = tk.Label(root, bg="#34495e")
weather_icon_label.pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 13), fg="white", bg="#34495e", justify="left")
result_label.pack(pady=10)

# ......Map Widget
map_widget = tkintermapview.TkinterMapView(root, width=600, height=350, corner_radius=10)
map_widget.set_position(20.5937, 78.9629)  # Default India center
map_widget.set_zoom(4)
map_widget.pack(pady=10)

# .............Run App....
root.mainloop()
