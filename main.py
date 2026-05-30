#RULE BASED CHATBOT AI ------
import datetime
import time


print("------Wellcome-----");
print("Hii i amm your ChatBot Ai");
name=input('Tell Me your Name  ');

presenthour=datetime.datetime.now().hour
  
if 5<= presenthour <=11:
    print("Good Morning " ,name)
elif 11<= presenthour <= 17:
    print("Good Noon Dear ",name)
elif 17 <= presenthour <= 23:
    print("Good Evening ",name)
else:
    print("Good Night ",name)



responses = {
    "hello": "Hi! How can I help you?",
    "hi": f"Hello there! {name}",
    "how are you": "I'm doing great! What about you?",
    "what is your name": "I'm a Rule-Based Chatbot.",
    "who created you": "I was created using Python.",
    "what can you do": "I can answer simple predefined questions.",
    "bye": "Goodbye! Have a nice day.",
    "thank you": "You're welcome!",
    "thanks": "Happy to help!",
    "what is python": "Python is a popular programming language.",
    "what is html": "HTML is used to create web pages.",
    "what is css": "CSS is used to style web pages.",
    "what is javascript": "JavaScript adds interactivity to websites.",
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    # Fun Questions
    "tell me a new joke": "Why do programmers hate nature? Because it has too many bugs!",
    "do you like pizza": "I can't eat pizza, but I've heard it's delicious!",
    "what is your favorite color": "I like all colors equally!",
    "can you dance": "I can dance in code, but not in real life!",
    "are you human": "No, I'm a chatbot created using Python.",

    # Motivational Questions
    "motivate me": "Believe in yourself. Every expert was once a beginner.",
    "i am feeling tired": "Take a short break and keep going. Progress is made one step at a time.",
    "i failed": "Failure is a lesson, not the end. Learn from it and try again.",
    "how can i stay focused": "Set small goals, avoid distractions, and celebrate your progress.",
    "give me a motivational quote": "Success is the sum of small efforts repeated day after day.",
    "help": "You can ask me basic questions about programming."
}

def generateResponse(UserQuestion):
        UserQuestion=UserQuestion.lower()
        if "what time is it" in UserQuestion:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            return f"Current time is {current_time}"

        
        for eachkey in responses:
            if eachkey in UserQuestion:
                return responses[eachkey]
        return "I am learn this is very soon , I am not able to answer now SORRY"     
        
#take user 
while True:
    UserQuestion = input("Ask what you want")
    reply=generateResponse(UserQuestion);
    print("Bot Response ", reply)
    
    if "bye" in UserQuestion.lower():
         break
     
    


