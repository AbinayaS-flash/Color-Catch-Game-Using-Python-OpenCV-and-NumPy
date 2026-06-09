import cv2
import numpy as np
import random

width = 600
height = 600

score = 0
lives = 3

basket_width = 120
basket_height = 20
basket_x = width // 2 - basket_width // 2

colors = [
    ((0, 0, 255), "RED"),
    ((255, 0, 0), "BLUE"),
    ((0, 255, 0), "GREEN")
]

basket_color_index = 0
ball_radius = 15


def create_ball():
    color_index = random.randint(0, 2)

    return {
        "x": random.randint(ball_radius, width - ball_radius),
        "y": 0,
        "speed": random.randint(4, 8) + score // 10,
        "color_index": color_index
    }


def move_paddle(event, x, y, flags, param):
    global basket_x

    if event == cv2.EVENT_MOUSEMOVE:
        basket_x = x - basket_width // 2


ball = create_ball()

cv2.namedWindow("Game")
cv2.setMouseCallback("Game", move_paddle)

while True:

    frame = np.zeros((height, width, 3), dtype=np.uint8)

    # Move ball
    ball["y"] += ball["speed"]

    # Basket coordinates
    by1 = height - 40
    by2 = by1 + basket_height

    basket_x = max(0, min(width - basket_width, basket_x))

    bx1 = basket_x
    bx2 = basket_x + basket_width

    # Collision detection
    if ball["y"] + ball_radius >= by1:

        if bx1 <= ball["x"] <= bx2:

            # Correct color caught
            if ball["color_index"] == basket_color_index:
                score += 1
            else:
                lives -= 1

            ball = create_ball()

        elif ball["y"] > height:
            lives -= 1
            ball = create_ball()

    # Draw ball
    cv2.circle(
        frame,
        (ball["x"], int(ball["y"])),
        ball_radius,
        colors[ball["color_index"]][0],
        -1
    )

    # Draw basket
    cv2.rectangle(
        frame,
        (basket_x, by1),
        (basket_x + basket_width, by2),
        colors[basket_color_index][0],
        -1
    )

    # Score
    cv2.putText(
        frame,
        f"Score: {score}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Lives
    cv2.putText(
        frame,
        f"Lives: {lives}",
        (430, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    # Instructions
    cv2.putText(
        frame,
        "Move Mouse/Touchpad To Control Basket",
        (80, 540),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        1
    )

    cv2.putText(
        frame,
        "SPACE = Change Color   Q = Quit",
        (120, 570),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        1
    )

    # Game Over
    if lives <= 0:

        cv2.putText(
            frame,
            "GAME OVER",
            (150, 320),
            cv2.FONT_HERSHEY_SIMPLEX,
            2,
            (0, 0, 255),
            4
        )

        cv2.imshow("Game", frame)
        cv2.waitKey(3000)
        break

    cv2.imshow("Game", frame)

    key = cv2.waitKey(20) & 0xFF

    if key == 32:  # SPACE
        basket_color_index = (basket_color_index + 1) % 3

    elif key == ord('q'):
        break

cv2.destroyAllWindows()