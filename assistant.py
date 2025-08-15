import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import os
import pyjokes
import smtplib
import requests

# ---------------- Voice Engine Setup ---------------- #
listener = sr.Recognizer()
engine = pyttsx3.init()
engine.setProperty('rate', 170)  
engine.setProperty('volume', 1)  

# ---------------- Talk Function ---------------- #
def talk(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- Take Command Function ---------------- #
def take_command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'assistant' in command:
                command = command.replace('assistant', '').strip()
    except:
        return ""
    return command

# ---------------- Email Sending ---------------- #
def send_email(to, subject, body):
    sender_email = "s19rutu@gmail.com" 
    sender_password = "srfk bmrq ywrt wkxt"  # Gmail App Password

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        email_message = f"Subject: {subject}\n\n{body}"
        server.sendmail(sender_email, to, email_message)
        server.quit()
        talk("Email has been sent successfully.")
    except Exception as e:
        talk("I could not send the email.")
        print(e)

# ---------------- Weather Info ---------------- #
def get_weather(city):
    api_key = "7d36f6e8d2ffcbadac0a847d00348e43"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(url).json()
        if response["cod"] == 200:
            temp = response["main"]["temp"]
            desc = response["weather"][0]["description"]
            talk(f"The temperature in {city} is {temp} degrees Celsius with {desc}.")
        else:
            talk("City not found.")
    except:
        talk("Sorry, I couldn't get the weather details.")

# ---------------- Reminder ---------------- #
def set_reminder(text):
    with open("reminders.txt", "a") as file:
        file.write(text + "\n")
    talk("Reminder noted.")

# ---------------- Lights Simulation ---------------- #
lights_on = False
def toggle_lights():
    global lights_on
    lights_on = not lights_on
    if lights_on:
        talk("Lights are now ON.")
    else:
        talk("Lights are now OFF.")

# ---------------- Main Assistant Logic ---------------- #
def run_assistant():
    command = take_command()
    print("You said:", command)

    if 'hello' in command or 'hi' in command:
        talk("Hello! How can I help you?")

    elif 'time' in command:
        time_now = datetime.datetime.now().strftime('%I:%M %p')
        talk(f"The time is {time_now}")

    elif 'date' in command:
        today = datetime.datetime.now().strftime('%B %d, %Y')
        talk(f"Today is {today}")

    elif 'search' in command:
        search_query = command.replace('search', '')
        talk(f"Searching {search_query}")
        pywhatkit.search(search_query)

    elif 'wikipedia' in command:
        topic = command.replace('wikipedia', '')
        info = wikipedia.summary(topic, sentences=2)
        talk(info)

    elif 'open notepad' in command:
        os.system('notepad')

    elif 'open chrome' in command:
        os.system('start chrome')

    elif 'play' in command:
        song = command.replace('play', '')
        talk(f"Playing {song}")
        pywhatkit.playonyt(song)

    elif 'joke' in command:
        talk(pyjokes.get_joke())

    elif 'weather' in command:
        talk("Which city?")
        city = take_command()
        get_weather(city)

    elif 'remind me' in command:
        reminder_text = command.replace('remind me', '').strip()
        set_reminder(reminder_text)

    elif 'turn on the lights' in command or 'turn off the lights' in command:
        toggle_lights()

    elif 'send email' in command:
        talk("Who is the recipient email?")
        to = take_command()
        talk("What is the subject?")
        subject = take_command()
        talk("What should I say in the email?")
        body = take_command()
        send_email(to, subject, body)

    elif 'stop' in command or 'exit' in command or 'quit' in command:
        talk("Goodbye!")
        return False

    else:
        talk("I didn't understand, please repeat.")

    return True

# ---------------- Main Loop ---------------- #
if __name__ == "__main__":
    talk("How can I help you?")
    while True:
        if not run_assistant():
            break