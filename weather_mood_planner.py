# St. John's Weather Mood Planner
# A simple Python project that gives mood-based recommendations
# based on St. John's, Newfoundland weather.

def get_weather_mood(condition, temperature, wind_speed):
    condition = condition.lower()

    if "fog" in condition:
        mood = "Silent Hill Newfoundland Edition"
        advice = "Wear layers, walk carefully, and pretend you are the main character in a mystery game."

    elif "rain" in condition:
        mood = "Classic St. John's Side Quest Weather"
        advice = "Bring a waterproof jacket. Do not trust umbrellas too much because the wind may betray you."

    elif "snow" in condition:
        mood = "Winter Boss Battle"
        advice = "Wear boots, gloves, and leave early. The sidewalks may be plotting against you."

    elif "sun" in condition or "clear" in condition:
        mood = "Rare St. John's Blessing"
        advice = "Go outside immediately. This weather may disappear in 15 minutes."

    elif "cloud" in condition:
        mood = "NPC Walking Weather"
        advice = "Good enough to go outside, but keep a jacket nearby because Newfoundland loves surprises."

    else:
        mood = "Unknown Weather Event"
        advice = "Prepare for anything. This is St. John's."

    if temperature <= -5:
        extra = "It is freezing. Dress like you are going on a side quest to the Arctic."
    elif temperature <= 5:
        extra = "It is cold. A hoodie alone is a bad life choice."
    elif temperature <= 15:
        extra = "It is cool. A light jacket should help."
    else:
        extra = "It is actually warm. Enjoy this rare moment."

    if wind_speed >= 40:
        wind_warning = "High wind warning: your umbrella has a high chance of becoming a flying object."
    elif wind_speed >= 25:
        wind_warning = "Windy day: secure your hair, hood, and emotional stability."
    else:
        wind_warning = "Wind is manageable today."

    return mood, advice, extra, wind_warning


def main():
    print("====================================")
    print(" St. John's Weather Mood Planner")
    print("====================================")
    print("This app gives you a funny mood and advice based on the weather.\n")

    condition = input("Enter the weather condition: ")
    temperature = float(input("Enter the temperature in Celsius: "))
    wind_speed = float(input("Enter the wind speed in km/h: "))

    mood, advice, extra, wind_warning = get_weather_mood(condition, temperature, wind_speed)

    print("\n---------- Today's Weather Mood ----------")
    print(f"Weather condition: {condition}")
    print(f"Temperature: {temperature}°C")
    print(f"Wind speed: {wind_speed} km/h")
    print("------------------------------------------")
    print(f"Mood: {mood}")
    print(f"Advice: {advice}")
    print(f"Temperature note: {extra}")
    print(f"Wind note: {wind_warning}")
    print("------------------------------------------")
    print("Stay safe and do not let the Newfoundland weather humble you.")


main()
