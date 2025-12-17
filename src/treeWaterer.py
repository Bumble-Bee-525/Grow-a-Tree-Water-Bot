import pyautogui
import time
import cv2

pyautogui.PAUSE = 2.5
pyautogui.FAILSAFE = True

counters = {
    "Trees watered": 0,
    "Bugs caught": 0,
    "Fruit caught": 0,
}

buttonImages = [
    {"filename": "waterIcon.png", "nVariable": "Trees watered", "confidence": 0.99},
    {"filename": "bugIcon.png", "nVariable": "Bugs caught", "confidence": 0.90},
    {"filename": "fruitIcon.png", "nVariable": "Fruit caught", "confidence": 0.90}
]


while True:
    # Scroll to bottom
    pyautogui.scroll(-5000)
    buttonsPressed = []

    # For each type of button, call search function to find on screen
    for buttonImage in buttonImages:
        try:
            # locateAllOnScreen will always error if no match is found, try-except must be used
            locationList = pyautogui.locateAllOnScreen(buttonImage["filename"], confidence=buttonImage["confidence"])
            # Click on all occurences
            if locationList:
                for location in locationList:
                    pyautogui.click(location.left + 5, location.top + 5, button="left")
                counters[buttonImage["nVariable"]] += 1
                buttonsPressed.append(buttonImage["nVariable"])
        except:
            pass

    try:
        # Click all dismissable messages, and ensure watering count is accurate
        locationList = pyautogui.locateAllOnScreen("dismissIcon.png", limit=5, confidence=0.95)
        if locationList:
            for location in locationList:
                pyautogui.click(location.left + 5, location.top + 5, button="left")
                counters[buttonsPressed.pop(0)] -= 1
    except:
        pass


    print(f"Approximately:\n {counters['Trees watered']} trees watered")
    print(f"{counters['Fruit caught']} Fruit caught")
    print(f"{counters['Bugs caught']} Bugs caught")
    print("Press Ctrl + C while in this terminal to kill this program.")
    time.sleep(8)