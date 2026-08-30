import cv2
import mediapipe as mp
import time

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from game_controller import (
    move_player,
    execute_action,
    set_profile
)

from game_profiles import choose_game

from gesture_recognition import (
    recognize_gesture,
    handle_gesture
)

from movement_detection import (
    detect_finger_direction
)

from direction_smoothing import (
    DirectionSmoother
)

from gesture_stability import (
    GestureStabilizer
)

from config import (
    MODEL_PATH,
    CAMERA_INDEX,
    COOLDOWN,
    GESTURE_COOLDOWN
)

from ui import (
    get_game_name,
    draw_ui
)


# ============================================================
# 1. LOAD MEDIAPIPE MODEL
# ============================================================

base_options = python.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=1
)

detector = vision.HandLandmarker.create_from_options(
    options
)


# ============================================================
# 2. OPEN WEBCAM
# ============================================================

cap = cv2.VideoCapture(
    CAMERA_INDEX
)

print("Starting AI Gesture Controller...")


# ============================================================
# 3. CONTROLLER STATE
# ============================================================

last_action_time = 0

# Direction lock
last_movement = "NONE"

# Direction smoothing
direction_smoother = DirectionSmoother(
    history_size=5
)

# Gesture stability
gesture_stabilizer = GestureStabilizer(
    history_size=5
)

# Previous gesture
previous_gesture = "UNKNOWN"

# Last gesture action time
last_gesture_time = 0

# Game mode
game_mode = False


# ============================================================
# 4. SELECT GAME PROFILE
# ============================================================

profile_id = choose_game()

set_profile(
    profile_id
)

game_name = get_game_name(
    profile_id
)


# ============================================================
# 5. MAIN LOOP
# ============================================================

while True:

    # ========================================================
    # CAPTURE FRAME
    # ========================================================

    ret, frame = cap.read()

    if not ret:

        print(
            "Could not access camera"
        )

        break


    # ========================================================
    # MIRROR CAMERA
    # ========================================================

    frame = cv2.flip(
        frame,
        1
    )


    # ========================================================
    # BGR → RGB
    # ========================================================

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    # ========================================================
    # CREATE MEDIAPIPE IMAGE
    # ========================================================

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )


    # ========================================================
    # DETECT HAND
    # ========================================================

    result = detector.detect(
        mp_image
    )


    # ========================================================
    # DEFAULT VALUES
    # ========================================================

    gesture = "UNKNOWN"

    movement = "NONE"


    # ========================================================
    # 6. HAND DETECTED
    # ========================================================

    if result.hand_landmarks:

        for hand_index, hand_landmarks in enumerate(
            result.hand_landmarks
        ):

            # =================================================
            # HANDEDNESS
            # =================================================

            handedness = (
                result.handedness[
                    hand_index
                ][0].category_name
            )


            # =================================================
            # INDEX FINGER
            # =================================================

            index_tip = hand_landmarks[8]

            index_pip = hand_landmarks[6]

            index_up = int(
                index_tip.y < index_pip.y
            )


            # =================================================
            # MIDDLE FINGER
            # =================================================

            middle_tip = hand_landmarks[12]

            middle_pip = hand_landmarks[10]

            middle_up = int(
                middle_tip.y < middle_pip.y
            )


            # =================================================
            # RING FINGER
            # =================================================

            ring_tip = hand_landmarks[16]

            ring_pip = hand_landmarks[14]

            ring_up = int(
                ring_tip.y < ring_pip.y
            )


            # =================================================
            # PINKY
            # =================================================

            pinky_tip = hand_landmarks[20]

            pinky_pip = hand_landmarks[18]

            pinky_up = int(
                pinky_tip.y < pinky_pip.y
            )


            # =================================================
            # THUMB
            # =================================================

            thumb_tip = hand_landmarks[4]

            thumb_ip = hand_landmarks[3]


            if handedness == "Right":

                thumb_up = int(
                    thumb_tip.x > thumb_ip.x
                )

            else:

                thumb_up = int(
                    thumb_tip.x < thumb_ip.x
                )


            # =================================================
            # FINGER PATTERN
            # =================================================

            finger_pattern = [
                thumb_up,
                index_up,
                middle_up,
                ring_up,
                pinky_up
            ]


            # =================================================
            # RAW GESTURE
            # =================================================

            raw_gesture = recognize_gesture(
                finger_pattern
            )


            # =================================================
            # GESTURE STABILITY
            # =================================================

            gesture = gesture_stabilizer.update(
                raw_gesture
            )


            # =================================================
            # GESTURE ACTION
            # =================================================

            current_time = time.time()


            if (
                gesture != "UNKNOWN"
                and
                gesture != previous_gesture
                and
                current_time - last_gesture_time
                > GESTURE_COOLDOWN
            ):

                action = handle_gesture(
                    gesture
                )


                if action != "NONE":

                    execute_action(
                        action
                    )


                    print(
                        "Gesture:",
                        gesture
                    )

                    print(
                        "Action:",
                        action
                    )


                    # =============================================
                    # RESUME
                    # =============================================

                    if action == "RESUME":

                        game_mode = True

                        last_movement = "NONE"

                        direction_smoother.reset()

                        gesture_stabilizer.reset()

                        print(
                            "GAME MODE: ON"
                        )


                    # =============================================
                    # PAUSE
                    # =============================================

                    elif action == "PAUSE":

                        game_mode = False

                        last_movement = "NONE"

                        direction_smoother.reset()

                        gesture_stabilizer.reset()

                        print(
                            "GAME MODE: OFF"
                        )


                previous_gesture = gesture

                last_gesture_time = current_time


            # =================================================
            # RAW FINGER DIRECTION
            # =================================================

            raw_movement = detect_finger_direction(
                hand_landmarks
            )


            # =================================================
            # DIRECTION SMOOTHING
            # =================================================

            movement = direction_smoother.update(
                raw_movement
            )


            # =================================================
            # DIRECTION LOCK
            # =================================================

            current_time = time.time()


            if game_mode:

                if (
                    movement in (
                        "LEFT",
                        "RIGHT",
                        "UP",
                        "DOWN"
                    )
                    and
                    movement != last_movement
                ):

                    if (
                        current_time - last_action_time
                        > COOLDOWN
                    ):

                        move_player(
                            movement
                        )


                        print(
                            "GAME ACTION:",
                            movement
                        )


                        last_action_time = current_time

                        last_movement = movement


            # =================================================
            # DRAW LANDMARK DOTS ONLY
            # =================================================

            for landmark in hand_landmarks:

                x = int(
                    landmark.x *
                    frame.shape[1]
                )

                y = int(
                    landmark.y *
                    frame.shape[0]
                )


                cv2.circle(
                    frame,
                    (x, y),
                    5,
                    (0, 255, 0),
                    -1
                )


    # ========================================================
    # 7. NO HAND
    # ========================================================

    else:

        movement = "NONE"

        last_movement = "NONE"

        direction_smoother.reset()

        gesture_stabilizer.reset()

        previous_gesture = "UNKNOWN"


    # ========================================================
    # 8. DRAW PROFESSIONAL UI
    # ========================================================

    frame = draw_ui(
        frame,
        game_name,
        game_mode,
        gesture,
        movement
    )


    # ========================================================
    # 9. SHOW CAMERA
    # ========================================================

    cv2.imshow(
        "Universal AI Gesture Controller",
        frame
    )


    # ========================================================
    # 10. EXIT
    # ========================================================

    if cv2.waitKey(1) & 0xFF == ord("q"):

        break


# ============================================================
# 11. CLEANUP
# ============================================================

cap.release()

cv2.destroyAllWindows()

detector.close()

print(
    "Hand detection stopped."
)