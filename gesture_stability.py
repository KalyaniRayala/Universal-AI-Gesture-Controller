from collections import deque


class GestureStabilizer:

    def __init__(self, history_size=5):

        self.history = deque(
            maxlen=history_size
        )


    def update(self, gesture):

        self.history.append(
            gesture
        )

        if not self.history:
            return "UNKNOWN"

        counts = {}

        for item in self.history:

            counts[item] = counts.get(
                item,
                0
            ) + 1

        stable_gesture = max(
            counts,
            key=counts.get
        )

        # Require majority
        if counts[stable_gesture] >= (
            len(self.history) // 2 + 1
        ):

            return stable_gesture

        return "UNKNOWN"


    def reset(self):

        self.history.clear()