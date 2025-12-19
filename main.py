import pyautogui as pag
import time

# Constant definitions
LEFT = 0
STILL = 1
RIGHT = 2
RELEASE = 3

FRAMES = 1 / 60
SECONDS = 1


# Add operations here
OPERATIONS = [
    (LEFT, 3 * SECONDS),
    (RELEASE, 3 * FRAMES),
    (STILL, 5 * SECONDS),
    (RIGHT, 30 * FRAMES)
]

def get_action_key(action_const):
    if action_const == LEFT:
        return "a"
    elif action_const == STILL:
        return None
    elif action_const == RIGHT:
        return "d"
    elif action_const == RELEASE:
        return "f"

def main():
    for (action, delay) in OPERATIONS:
        action_key = get_action_key(action)
        if action_key is None:
            continue

        pag.keyDown(action_key)
        time.sleep(delay)
        pag.keyUp(action_key)


if __name__ == "__main__":
    time.sleep(5)
    main()