import requests

def get_weather(city):
    api_key = "feff0d021950e711805acf0e5e8c4d9c"  # Replace with a valid OpenWeatherMap API key
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Celsius; use "imperial" for Fahrenheit
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)  # 10-second timeout
        
        print(f"HTTP Status Code: {response.status_code}")  # Debug: show status code
        print(f"Raw Response Text: {response.text[:500]}")  # Debug: show first 500 chars of response
        
        # Check if the response is successful
        if response.status_code == 200:
            try:
                data = response.json()
                # Display parsed weather info
                print(f"Weather in {city}:\n")
                print(f"🌡 Temperature: {data['main']['temp']}°C")
                print(f"☁ Condition: {data['weather'][0]['description'].capitalize()}")
                print(f"💧 Humidity: {data['main']['humidity']}%")
                print(f"💨 Wind Speed: {data['wind']['speed']} m/s")
            except ValueError:
                print("Error: Failed to decode JSON from response.")
        elif response.status_code == 401:
            print("Error: Unauthorized. Invalid API key.")
        elif response.status_code == 404:
            print("Error: City not found. Please check the city name.")
        else:
            print(f"Error: Received unexpected status code {response.status_code}")
    except requests.exceptions.Timeout:
        print("Error: Request timed out. Check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"Error: Request failed: {str(e)}")

# Prompt the user for city name
if __name__ == "__main__":
    city_input = input("Enter city name: ").strip()
    get_weather(city_input)
