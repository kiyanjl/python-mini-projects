move_distance = 40  # Increased speed
up = 90
down = 270
left = 180
right = 0

class Move:
    def __init__(self, com):
        self.component = com
        self.head = self.component[0]  # Reference to the head segment

    def up(self):
        if self.head.heading() != down:
            self.head.setheading(up)
            self.head.forward(move_distance)  # Move forward

    def down(self):
        if self.head.heading() != up:
            self.head.setheading(down)
            self.head.forward(move_distance)  # Move forward

