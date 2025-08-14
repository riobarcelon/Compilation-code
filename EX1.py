def check_weather(temperature, humidity, cloudiness):
    if humidity > 80 and cloudiness > 70:
        return "It might rain today. Take an umbrella!"

    elif temperature > 30:
        return "It's hot today. Drink plenty of water!"

    elif temperature < 10:
        return "It's cold today. Wear warm clothes!"

    elif cloudiness > 60:
        return "It's cloudy today. Good day for indoor activities!"

    elif cloudiness < 30 and temperature > 20:
        return "It's sunny and warm. Great day to be outside!"

    else:
        return "Weather is moderate today. Have a nice day!"


if __name__ == "__main__":
    # Get user input
    print("=== Weather Checker ===")
    temp = float(input("Enter temperature (°C): "))
    humidity = float(input("Enter humidity (0-100): "))
    clouds = float(input("Enter cloudiness (0-100): "))

    # Check weather
    result = check_weather(temp, humidity, clouds)
    print(f"\nWeather check: {result}")

    # Also show the test examples
    print("\n=== Test Examples ===")
    temp2 = 5
    humidity2 = 85
    clouds2 = 80
    result2 = check_weather(temp2, humidity2, clouds2)
    print(f"Test 1 - Cold and rainy: {result2}")

    temp3 = 25
    humidity3 = 45
    clouds3 = 20
    result3 = check_weather(temp3, humidity3, clouds3)
    print(f"Test 2 - Sunny and warm: {result3}")
