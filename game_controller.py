import pyautogui

from game_profiles import get_key, get_control_key


# ============================================================
# CURRENT GAME PROFILE
# ============================================================

CURRENT_PROFILE = "1"


def set_profile(profile_id):

    global CURRENT_PROFILE

    CURRENT_PROFILE = profile_id

    print(
        "Controller profile changed:",
        CURRENT_PROFILE
    )


# ============================================================
# MOVEMENT
# ============================================================

def move_player(direction):

    key = get_key(
        CURRENT_PROFILE,
        direction
    )

    if key is not None:

        print("ACTION:", direction)
        print("KEY:", key)

        pyautogui.press(key)


# ============================================================
# PAUSE / RESUME
# ============================================================

def execute_action(action):

    key = get_control_key(
        CURRENT_PROFILE,
        action
    )

    if key is not None:

        print(
            "GAME ACTION:",
            action
        )

        print(
            "KEY:",
            key
        )

        pyautogui.press(key)

    else:

        print(
            "No key configured for:",
            action
        )