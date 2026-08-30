from collections import deque


class DirectionSmoother:

    def __init__(self, history_size=5):

        self.history = deque(
            maxlen=history_size
        )


    def update(self, direction):

        self.history.append(direction)

        valid_directions = [
            d for d in self.history
            if d != "NONE"
        ]

        if not valid_directions:
            return "NONE"

        # Count occurrences
        counts = {}

        for d in valid_directions:

            counts[d] = counts.get(d, 0) + 1

        # Most common direction
        best_direction = max(
            counts,
            key=counts.get
        )

        return best_direction


    def reset(self):

        self.history.clear()