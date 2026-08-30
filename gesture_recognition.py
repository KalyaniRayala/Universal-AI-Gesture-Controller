# ============================================================
# GESTURE RECOGNITION MODULE
# ============================================================


def recognize_gesture(finger_pattern):

    """
    Recognize hand gestures from finger pattern.

    finger_pattern format:

    [thumb, index, middle, ring, pinky]

    1 = finger extended
    0 = finger folded
    """

    thumb, index, middle, ring, pinky = finger_pattern


    # ========================================================
    # OPEN PALM
    # ========================================================

    if finger_pattern == [1, 1, 1, 1, 1]:

        return "OPEN_PALM"


    # ========================================================
    # FIST
    # ========================================================

    if finger_pattern == [0, 0, 0, 0, 0]:

        return "FIST"


    # ========================================================
    # THUMBS UP
    # ========================================================

    if (
        thumb == 1
        and index == 0
        and middle == 0
        and ring == 0
        and pinky == 0
    ):

        return "THUMBS_UP"


    # ========================================================
    # VICTORY
    # ========================================================

    if (
        thumb == 0
        and index == 1
        and middle == 1
        and ring == 0
        and pinky == 0
    ):

        return "VICTORY"


    # ========================================================
    # UNKNOWN
    # ========================================================

    return "UNKNOWN"


# ============================================================
# GESTURE → ACTION
# ============================================================


def handle_gesture(gesture):

    """
    Convert recognized gesture into controller action.
    """

    if gesture == "THUMBS_UP":

        return "RESUME"


    elif gesture == "FIST":

        return "PAUSE"


    else:

        return "NONE"