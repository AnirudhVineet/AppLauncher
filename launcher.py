import speech_recognition as sr
import subprocess
import webbrowser
import os
from selenium import webdriver
import pyautogui, time
import pygetwindow as gw

recog = sr.Recognizer()
active = 0
apps_open = {
    "notepad": "notepad.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
}

apps_close = {
    "notepad": "notepad.exe",
    "chrome": "chrome.exe",
    "brave": "brave.exe"
}

websites = {
    "instagram": "https://www.instagram.com",
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "amazon": "https://www.amazon.in/",
    "whatsapp": "https://web.whatsapp.com/"
}



while True:
    try:
        with sr.Microphone() as mic:
            recog.adjust_for_ambient_noise(mic, duration=0.5)
            print("🎤 Say a command...")

            audio = recog.listen(mic, phrase_time_limit=5)
            text = recog.recognize_google(audio).lower().strip()
            print("✅ You said:", text)

            for app in apps_open:
                if f"open {app}" in text:
                    subprocess.Popen(apps_open[app])
                    break

            for site in websites:
                if f"open {site}" in text:
                    webbrowser.open(websites[site])
                    break

            for app in apps_close:
                if f"close {app}" in text:
                    os.system(f'taskkill /f /im {apps_close[app]}')
                    break

            if text.startswith("youtube search "):
                query = text[14:]
                webbrowser.open("https://www.youtube.com/results?search_query=" + query)

            if text.startswith("google search "):
                query = text[13:]
                webbrowser.open("https://www.google.com/search?q=" + query)

            if text.startswith("brave search "):
                query = text[12:]
                webbrowser.open("https://search.brave.com/search?q=" + query)

            if text == "close tab":
                pyautogui.hotkey('ctrl', 'w')

            if text == "move tab left":
                pyautogui.hotkey('ctrl', 'shift', 'tab')
            
            if text == "move tab right":
                pyautogui.hotkey('ctrl', 'tab')

            if text == "open new tab":
                pyautogui.hotkey('ctrl', 't')

            if text == "open incognito":
                pyautogui.hotkey('ctrl', 'shift', 'n')

            if text == "change window":
                pyautogui.hotkey('alt', 'tab')
                
            if text == "close window":
                pyautogui.hotkey('alt', 'f4')
            
            if active == 0 and text == "play video":
                pyautogui.press('space')
                active = 1
            if active == 1 and text == "pause video":
                pyautogui.press('space')
                active = 0


    except sr.UnknownValueError:
        print("❌ Could not understand audio, please try again.")

