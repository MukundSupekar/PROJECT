import requests
import tkinter as tk
from tkinter import ttk, messagebox
import sys

class WeatherApp:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, city):
        """Fetch weather data from OpenWeather API"""
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return None
    
    def format_weather(self, data):
        """Format weather data into readable string"""
        if not data:
            return "Unable to fetch weather data. Please check city name and API key."
        
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        feels_like = data['main']['feels_like']
        humidity = data['main']['humidity']
        pressure = data['main']['pressure']
        description = data['weather'][0]['description'].capitalize()
        wind_speed = data['wind']['speed']
        
        weather_info = f"""
Weather in {city}, {country}
{'=' * 40}
Temperature: {temp}°C
Feels Like: {feels_like}°C
Condition: {description}
Humidity: {humidity}%
Pressure: {pressure} hPa
Wind Speed: {wind_speed} m/s
        """
        return weather_info.strip()

class WeatherGUI:
    def __init__(self, api_key):
        self.weather_app = WeatherApp(api_key)
        self.root = tk.Tk()
        self.root.title("Weather App")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the GUI interface"""
        # Title
        title = tk.Label(
            self.root, 
            text="🌤️ Weather App", 
            font=("Arial", 20, "bold"),
            pady=20
        )
        title.pack()
        
        # Input frame
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        tk.Label(
            input_frame, 
            text="Enter City:", 
            font=("Arial", 12)
        ).pack(side=tk.LEFT, padx=5)
        
        self.city_entry = tk.Entry(
            input_frame, 
            font=("Arial", 12),
            width=20
        )
        self.city_entry.pack(side=tk.LEFT, padx=5)
        self.city_entry.bind('<Return>', lambda e: self.fetch_weather())
        
        # Search button
        search_btn = tk.Button(
            input_frame,
            text="Get Weather",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=10,
            pady=5,
            command=self.fetch_weather
        )
        search_btn.pack(side=tk.LEFT, padx=5)
        
        # Result text area
        result_frame = tk.Frame(self.root, pady=10)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        scrollbar = tk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.result_text = tk.Text(
            result_frame,
            font=("Courier", 11),
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            bg="#f0f0f0",
            padx=10,
            pady=10
        )
        self.result_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.result_text.yview)
        
        # Initial message
        self.result_text.insert(1.0, "Enter a city name and click 'Get Weather' to see the forecast!")
        self.result_text.config(state=tk.DISABLED)
    
    def fetch_weather(self):
        """Fetch and display weather data"""
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name!")
            return
        
        data = self.weather_app.get_weather(city)
        weather_info = self.weather_app.format_weather(data)
        
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, weather_info)
        self.result_text.config(state=tk.DISABLED)
        
        if not data:
            messagebox.showerror("Error", "Could not fetch weather data. Check city name or API key.")
    
    def run(self):
        """Start the GUI application"""
        self.root.mainloop()

def cli_mode(api_key):
    """Run weather app in CLI mode"""
    weather_app = WeatherApp(api_key)
    print("\n🌤️  Weather App - CLI Mode")
    print("=" * 40)
    
    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()
        
        if city.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        
        if not city:
            print("Please enter a valid city name.")
            continue
        
        data = weather_app.get_weather(city)
        print("\n" + weather_app.format_weather(data))

if __name__ == "__main__":
    # Replace with your OpenWeather API key
    API_KEY = "84e30c21b767b5083bb58421adb7d4e1"
    
    if API_KEY == "your_api_key_here":
        print("⚠️  Please set your OpenWeather API key in the code!")
        print("Get your free API key at: https://openweathermap.org/api")
        sys.exit(1)
    
    # Choose mode
    print("Weather App")
    print("1. GUI Mode")
    print("2. CLI Mode")
    choice = input("Select mode (1/2): ").strip()
    
    if choice == "1":
        app = WeatherGUI(API_KEY)
        app.run()
    elif choice == "2":
        cli_mode(API_KEY)
    else:
        print("Invalid choice. Starting GUI mode by default...")
        app = WeatherGUI(API_KEY)
        app.run()