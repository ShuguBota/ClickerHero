import threading
import time
import keyboard
import pyautogui
import random

auto_clicking = False
click_thread = None

def get_wiggle_coords(x, y, wiggle=100):
    return x + random.randint(-wiggle, wiggle), y + random.randint(-wiggle, wiggle)

KILL_X, KILL_Y = -496, 854
ARENA_X, ARENA_Y = -400, 430
 
POWERUP_X = -918
POWERUP_Ys = [675, 750, 840, 930, 1010, 1100, 1180, 1250, 1350]

def auto_click():
    while auto_clicking:
        pyautogui.click()

def log_mouse_position():
    while True:
        x, y = pyautogui.position()
        print(f"Mouse position: X={x}, Y={y}")
        if auto_clicking: #  This might cause problems if I need to move mouse somewhere else and an action is trying to be played
            pyautogui.moveTo(get_wiggle_coords(KILL_X, KILL_Y))
        time.sleep(1)

# Added so the level can be incremented (idea is to try incrementing it once in a while)
def arena_change():
    while True:
        if auto_clicking:
            time.sleep(5)
            pyautogui.moveTo(ARENA_X, ARENA_Y)  
            pyautogui.click() 
            print(f"Clicked at arena position: X={ARENA_X}, Y={ARENA_Y}")
            pyautogui.moveTo(KILL_X, KILL_Y)
        else:
            time.sleep(1)

# Added so the power-ups can be clicked
# Noticed that power-ups can be clicked by pressing numbers 1-9
# TODO: Fix to have numbers
def power_ups():
    while True:
        if auto_clicking:
            time.sleep(30) 

            for y in POWERUP_Ys:
                pyautogui.moveTo(POWERUP_X, y) 
                pyautogui.click()
                print(f"Clicked at power-up position: X={POWERUP_X}, Y={y}")
                time.sleep(0.1)
        else:
            time.sleep(1)

def toggle_auto_click():
    global auto_clicking, click_thread
    auto_clicking = not auto_clicking
    if auto_clicking:
        pyautogui.moveTo(KILL_X, KILL_Y)  # Move mouse to rest position only when starting
        click_thread = threading.Thread(target=auto_click) 
        click_thread.daemon = True
        click_thread.start()
        print("Auto-clicking started.")
    else:
        print("Auto-clicking stopped.")

# Start mouse position logging in a separate thread
mouse_log_thread = threading.Thread(target=log_mouse_position)
mouse_log_thread.daemon = True
mouse_log_thread.start()

# Arena change thread
arena_change_thread = threading.Thread(target=arena_change)
arena_change_thread.daemon = True
arena_change_thread.start()
 
# Power Ups
power_up_thread = threading.Thread(target=power_ups)
power_up_thread.daemon = True
power_up_thread.start()
  
keyboard.add_hotkey('space', toggle_auto_click)

print("Press SPACE to start/stop auto-clicking. Press ESC to exit.")

keyboard.wait('esc')  # Keeps the script running until 