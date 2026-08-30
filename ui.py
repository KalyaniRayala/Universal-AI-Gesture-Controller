# ============================================================
# USER INTERFACE
# ============================================================


def get_game_name(profile_id):

    games = {
        1: "SUBWAY SURFERS",
        2: "CHROME DINO",
        3: "WASD GAME"
    }

    return games.get(
        profile_id,
        "UNKNOWN"
    )


def get_direction_symbol(direction):

    symbols = {
        "UP": "↑ UP",
        "DOWN": "↓ DOWN",
        "LEFT": "← LEFT",
        "RIGHT": "→ RIGHT",
        "NONE": "—"
    }

    return symbols.get(
        direction,
        "—"
    )


def get_controller_status(game_mode):

    if game_mode:
        return "ACTIVE"

    return "STOPPED"


def draw_ui(
    frame,
    game_name,
    game_mode,
    gesture,
    movement
):

    # ========================================================
    # PANEL
    # ========================================================

    panel_x = 10
    panel_y = 10
    panel_width = 430
    panel_height = 250

    overlay = frame.copy()

    # Dark translucent panel
    import cv2

    cv2.rectangle(
        overlay,
        (
            panel_x,
            panel_y
        ),
        (
            panel_x + panel_width,
            panel_y + panel_height
        ),
        (20, 20, 20),
        -1
    )

    frame[:] = cv2.addWeighted(
        overlay,
        0.75,
        frame,
        0.25,
        0
    )


    # ========================================================
    # TITLE
    # ========================================================

    cv2.putText(
        frame,
        "UNIVERSAL GESTURE CONTROLLER",
        (25, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2
    )


    # ========================================================
    # GAME
    # ========================================================

    cv2.putText(
        frame,
        f"GAME: {game_name}",
        (25, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )


    # ========================================================
    # STATUS
    # ========================================================

    status = get_controller_status(
        game_mode
    )

    status_text = f"STATUS: {status}"

    status_color = (
        (0, 255, 0)
        if game_mode
        else
        (0, 0, 255)
    )

    cv2.putText(
        frame,
        status_text,
        (25, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        status_color,
        2
    )


    # ========================================================
    # GESTURE
    # ========================================================

    cv2.putText(
        frame,
        f"GESTURE: {gesture}",
        (25, 145),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )


    # ========================================================
    # DIRECTION
    # ========================================================

    direction_text = get_direction_symbol(
        movement
    )

    cv2.putText(
        frame,
        f"DIRECTION: {direction_text}",
        (25, 180),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 0),
        2
    )


    # ========================================================
    # CONTROLS
    # ========================================================

    cv2.putText(
        frame,
        "INDEX FINGER = MOVE",
        (25, 215),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (255, 255, 255),
        1
    )


    cv2.putText(
        frame,
        "THUMBS UP = START | FIST = STOP",
        (25, 240),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.45,
        (255, 255, 255),
        1
    )


    return frame