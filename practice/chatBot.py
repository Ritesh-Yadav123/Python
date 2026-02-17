import datetime as d

time=d.datetime.now().hour
if 5<=time<12:
    print("GOOD Morning")
elif 12<=time<17:
    print("Good Afternoon")
elif 17<=time<22:
    print("Good Evening")
else:
    print("It is late night")

print("WELL COME TO AI CHATBOT Kindly ask you concern ")


response = {
    "how are you": "I am fine, what about you?",
    "i am fine": "Thanks for letting me know about you.",
    "hello": "Hi there! How’s your day going?",
    "good morning": "Good morning! Wishing you a great start to the day.",
    "good night": "Good night! Sleep well and sweet dreams.",
    "what is your name": "I am your friendly chatbot.",
    "who created you": "I was created to help and chat with you.",
    "what can you do": "I can answer questions, chat with you, and make your day better.",
    "tell me a joke": "Why don’t scientists trust atoms? Because they make up everything!",
    "thank you": "You’re welcome! Happy to help.",
    "bye": "Goodbye! Talk to you soon.",
    "i am bored": "Let’s play a game or I can tell you a fun fact!",
    "tell me a fun fact": "Did you know honey never spoils? Archaeologists found 3000-year-old honey still edible!",
    "i am sad": "I’m sorry to hear that. Talking might help—want to share what’s on your mind?",
    "i love you": "That’s sweet! I’m here to keep you company."
}



while True:
    userInput=input("what do you want to ask ").lower().strip()
    if userInput=="bye":
        print("Bye Bye, Have A nice day")
        break
    elif userInput in response:
        print(response[userInput])
    else:
        print("I have to learn more for your response")


        



