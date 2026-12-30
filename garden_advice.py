"""Give gardening advice based on the season and plant type."""

SEASON_ADVICE = {
    "spring": "Start sowing seeds and prepare your soil with compost.",
    "summer": "Water your plants regularly and provide some shade.",
    "autumn": "Clear fallen leaves and add mulch around your plants.",
    "winter": "Protect your plants from frost with covers.",
}
PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
}


def get_season_advice(season):
    """Return advice for the given season."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def get_plant_advice(plant_type):
    """Return advice for the given type of plant."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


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