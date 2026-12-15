# import os
# from datetime import datetime

# def take_screenshot(driver,name="screenshot"):
#     folder = "screenshots"
#     if not os.path.exists(folder):
#         os.makedirs(folder)
#     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#     filepath = f"{folder}/{name}/{timestamp}.png"
#     driver.save_screenshot(filepath)
#     print(f"Screensht saved {filepath}")    


import os
from datetime import datetime

def take_screenshot(driver, name="screenshot"):
    folder = "screenshots"

    # Create screenshots folder if it doesn't exist
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Create screenshot filename
    filepath = os.path.join(folder, f"{name}_{timestamp}.png")

    # Save screenshot
    success = driver.save_screenshot(filepath)

    if success:
        print(f"Screenshot saved successfully: {filepath}")
    else:
        print(f"Screenshot failed: {filepath}")
