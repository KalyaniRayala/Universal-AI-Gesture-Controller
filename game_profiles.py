# ============================================================
# UNIVERSAL GAME PROFILES
# ============================================================

GAME_PROFILES = {

    "1": {
        "name": "SUBWAY SURFERS",

        "keys": {
            "LEFT": "left",
            "RIGHT": "right",
            "UP": "up",
            "DOWN": "down"
        },

        "pause_key": "esc",
        "resume_key": "enter"
    },

    "2": {
        "name": "CHROME DINO",

        "keys": {
            "LEFT": "left",
            "RIGHT": "right",
            "UP": "space",
            "DOWN": "down"
        },

        "pause_key": "esc",
        "resume_key": "space"
    },

    "3": {
        "name": "WASD GAME",

        "keys": {
            "LEFT": "a",
            "RIGHT": "d",
            "UP": "w",
            "DOWN": "s"
        },

        "pause_key": "esc",
        "resume_key": "enter"
    }
}


def choose_game():

    print("\n==============================")
    print("   UNIVERSAL GESTURE CONTROLLER")
    print("==============================")

    print("1. Subway Surfers")
    print("2. Chrome Dino")
    print("3. WASD Game")

    while True:

        choice = input("\nSelect game (1-3): ").strip()

        if choice in GAME_PROFILES:

            profile = GAME_PROFILES[choice]

            print(
                f"\nSelected Game: {profile['name']}"
            )

            return choice

        print(
            "Invalid choice. Please select 1, 2, or 3."
        )


def get_key(profile_id, action):

    profile = GAME_PROFILES[profile_id]

    return profile["keys"].get(action)


def get_control_key(profile_id, action):

    profile = GAME_PROFILES[profile_id]

    if action == "PAUSE":
        return profile["pause_key"]

    elif action == "RESUME":
        return profile["resume_key"]

    return None