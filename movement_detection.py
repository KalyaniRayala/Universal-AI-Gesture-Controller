# ============================================================
# MOVEMENT / FINGER DIRECTION DETECTION
# ============================================================

from config import FINGER_DIRECTION_THRESHOLD


def detect_finger_direction(hand_landmarks):

    """
    Detect the direction in which the index finger is pointing.

    Returns:
        "UP"
        "DOWN"
        "LEFT"
        "RIGHT"
        "NONE"
    """

    # ========================================================
    # INDEX FINGER LANDMARKS
    # ========================================================

    index_mcp = hand_landmarks[5]
    index_pip = hand_landmarks[6]
    index_tip = hand_landmarks[8]


    # ========================================================
    # FINGER MOVEMENT VECTOR
    # ========================================================

    dx = index_tip.x - index_mcp.x
    dy = index_tip.y - index_mcp.y


    # ========================================================
    # FINGER LENGTH
    # ========================================================

    finger_length = (
        (dx ** 2 + dy ** 2) ** 0.5
    )


    # Finger is not clearly extended
    if finger_length < 0.05:

        return "NONE"


    # ========================================================
    # DIRECTION STRENGTH
    # ========================================================

    horizontal_strength = abs(dx)
    vertical_strength = abs(dy)


    # ========================================================
    # HORIZONTAL DIRECTION
    # ========================================================

    if horizontal_strength > vertical_strength:

        # Not enough horizontal movement
        if (
            horizontal_strength
            < FINGER_DIRECTION_THRESHOLD
        ):

            return "NONE"


        if dx > 0:

            return "RIGHT"

        else:

            return "LEFT"


    # ========================================================
    # VERTICAL DIRECTION
    # ========================================================

    else:

        # Not enough vertical movement
        if (
            vertical_strength
            < FINGER_DIRECTION_THRESHOLD
        ):

            return "NONE"


        # MediaPipe coordinates:
        #
        # smaller Y = UP
        # larger Y   = DOWN

        if dy < 0:

            return "UP"

        else:

            return "DOWN"