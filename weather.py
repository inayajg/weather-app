import requests
API_KEY= "6910863e75bf5e38a50e2427c85b486e"
BASE_URL= "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    print(url)
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        city_name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]
        wind = data["wind"]["speed"]
        print(f"\n📍 {city_name}, {country}")
        print(f"🌡 Temperature: {temp}°C")
        print(f"☁️ Condition: {weather}")
        print(f"💨 Wind Speed: {wind} m/s\n")
    else:
        print("⚠️ City not found. Try again.")

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
