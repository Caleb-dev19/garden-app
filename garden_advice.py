"""Give gardening advice based on the season and plant type."""


def get_season_advice(season):
    """Return advice for the given season."""
    if season == "summer":
        return "Water your plants regularly and provide some shade."
    if season == "winter":
        return "Protect your plants from frost with covers."
    return "No advice for this season."


def get_plant_advice(plant_type):
    """Return advice for the given type of plant."""
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    if plant_type == "vegetable":
        return "Keep an eye out for pests!"
    return "No advice for this type of plant."


def main():
    """Ask the user for their details and print the advice."""
    # strip() and lower() let " Summer " match "summer"
    season = input("Enter the season: ").strip().lower()
    plant_type = input("Enter the plant type: ").strip().lower()

    print(get_season_advice(season))
    print(get_plant_advice(plant_type))


# Only run when the file is executed directly, not when imported
if __name__ == "__main__":
    main()
