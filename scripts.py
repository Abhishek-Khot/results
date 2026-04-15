from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Chrome options
options = Options()
options.add_argument("--autoplay-policy=no-user-gesture-required")

driver = webdriver.Chrome(options=options)
driver.maximize_window()



def login():
    driver.get("https://online.vtu.ac.in/auth/login")

    print("🔐 Logging in...")

    email = "khotabhishek15@gmail.com"
    password = "FORGOT 123"

    wait = WebDriverWait(driver, 20)

    # 🔥 Try multiple ways to find email field
    try:
        email_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
    except:
        try:
            email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Email']")))
        except:
            email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input")))

    # 🔥 Password field
    try:
        password_input = driver.find_element(By.NAME, "password")
    except:
        password_input = driver.find_elements(By.XPATH, "//input")[1]

    # Fill credentials
    email_input.clear()
    email_input.send_keys(email)

    password_input.clear()
    password_input.send_keys(password)

    # 🔥 Click login button (robust)
    try:
        login_btn = driver.find_element(By.XPATH, "//button[@type='submit']")
    except:
        login_btn = driver.find_element(By.XPATH, "//button")

    driver.execute_script("arguments[0].click();", login_btn)

    print("✅ Login submitted")

    # Wait for redirect
    wait.until(EC.url_contains("/student"))

    print("🚀 Logged in successfully")
    
def play_video():
    try:
        driver.switch_to.default_content()

        print("🔍 Waiting for iframe...")

        iframe = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//iframe[contains(@src,'youtube')]"))
        )

        driver.switch_to.frame(iframe)

        print("🎬 Inside iframe")

        player = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.html5-video-player"))
        )

        # 🔥 SINGLE CLICK ONLY
        ActionChains(driver).move_to_element(player).click().perform()
        time.sleep(2)

        return True

    except Exception as e:
        print("⚠ Play error:", e)
        driver.switch_to.default_content()
        return False

def wait_for_video_end():
    try:
        print("⏳ Watching video...")

        start_time = time.time()

        while True:
            data = driver.execute_script("""
                let v = document.querySelector('video');
                if (!v) return null;
                return {time: v.currentTime, duration: v.duration};
            """)

            if not data:
                time.sleep(1)
                continue

            current = data["time"]
            duration = data["duration"]

            # ✅ normal end
            if duration > 0 and (duration - current < 2):
                print("✅ Video completed")
                return True

            # 🔥 FAILSAFE → if stuck > 60 sec
            if time.time() - start_time > 60:
                print("⚠ Timeout → forcing next video")
                return True

            time.sleep(2)

    except Exception as e:
        print("⚠ End error:", e)
        return True




def go_to_next_video():
    try:
        driver.switch_to.default_content()
        time.sleep(2)

        print("➡ Finding next lecture...")

        # 🔥 Get all lectures currently visible
        lectures = driver.find_elements(By.XPATH,
            "//div[contains(@class,'cursor-pointer')]"
        )

        current_index = -1

        for i, lec in enumerate(lectures):
            if "Playing" in lec.text:
                current_index = i
                break

        # ✅ NEXT lecture in SAME week
        if current_index != -1 and current_index + 1 < len(lectures):
            print("▶ Next lecture in same week")
            driver.execute_script("arguments[0].click();", lectures[current_index + 1])
            time.sleep(5)
            return True

        # ❗ END OF WEEK → CLOSE CURRENT + OPEN NEXT
        print("📦 Switching to next week...")

        weeks = driver.find_elements(By.XPATH, "//button[@data-state]")

        current_week = None

        # 🔥 find current open week
        for i, w in enumerate(weeks):
            if w.get_attribute("data-state") == "open":
                current_week = i
                break

        if current_week is None:
            print("⚠ Could not detect current week")
            return False

        # 🔥 CLOSE current week
        driver.execute_script("arguments[0].click();", weeks[current_week])
        time.sleep(1)

        # 🔥 OPEN next week
        if current_week + 1 >= len(weeks):
            print("🎉 Course completed!")
            return False

        driver.execute_script("arguments[0].click();", weeks[current_week + 1])
        time.sleep(3)

            # 🔥 Wait until lectures appear
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(@class,'cursor-pointer')]"))
        )

        new_lectures = driver.find_elements(By.XPATH,
            "//div[contains(@class,'cursor-pointer')]"
        )

        if new_lectures:
            print("▶ Starting first lecture of next week")
            driver.execute_script("arguments[0].click();", new_lectures[0])
            time.sleep(5)
            return True

        print("⚠ No lectures found in next week")
        return False

    except Exception as e:
        print("⚠ Next error:", e)
        return False



def wait_for_new_video_load():
    try:
        print("🔄 Waiting for new video to load...")

        WebDriverWait(driver, 15).until(
            lambda d: d.execute_script("""
                let v = document.querySelector('video');
                return v && v.currentTime < 1;
            """)
        )

        print("✅ New video started")

    except:
        print("⚠ Video load detection failed")



# 🚀 MAIN FLOW
login()

driver.get("https://online.vtu.ac.in/student/learning/1-block-chain-and-its-applications")
time.sleep(5)


while True:
    if not play_video():
        time.sleep(3)
        continue

    wait_for_video_end()

    if not go_to_next_video():
        break

    wait_for_new_video_load()
