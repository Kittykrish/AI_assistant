# here all the actions will be performed

import text_to_speech
import speech_to_text
import datetime
import webbrowser

def action(data):
    user_data= data.lower()

    if "what is your name" in user_data:
        text_to_speech.text_to_speech(" My Name is AI Human")
        return "My Name is AI Human"

    elif "hello" in user_data or "hey" in user_data:
        text_to_speech.text_to_speech("Hey , How Can i help you")
        return "Hey , How Can i help you"

    elif "good morning" in user_data:
        text_to_speech.text_to_speech("Hey , Good Morning")
        return "Hey , Good Morning"

    elif "what is the time now" in user_data:
        current_time=datetime.datetime.now()
        time=f"{current_time.hour} Hour : {current_time.minute} Minute"
        text_to_speech.text_to_speech(time)
        return time

    elif "shutdown" in user_data:
        text_to_speech.text_to_speech("ok sir")
        return "ok sir"

    elif "play music" in user_data:
        webbrowser.open("https://spotify.com")
        text_to_speech.text_to_speech("Opening Music Player Enjoy Your Favourite Music")
        return "Opening Music Player"


    elif "Open youtube" in user_data:
        webbrowser.open("https://youtube.com")
        text_to_speech.text_to_speech("Opening You tube")
        return "Opening You tube"

    elif "open google" in user_data:
        webbrowser.open("https://google.com")
        text_to_speech.text_to_speech("Opening Google")
        return "Opening Google"

    else:
        text_to_speech.text_to_speech("I am Not Able to understand")
        return "I am Not Able to understand"


    
    