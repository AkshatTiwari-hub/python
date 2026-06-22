# Ai Study Buddy (rule based )
import time
import datetime

name=input("hello bro: enter your name: ")
hrs=datetime.datetime.now().hour
if (5<=hrs<=11):
    print("GOOD MORNING : ",name)
elif(12<=hrs<=17):   
    print("GOOD AFTERNOON : ",name)
elif(18<=hrs<=20):
    print("GOOD EVENING : ",name)
else:
    print("GOOD NIGHT : ",name)

print("HEY DUDE! WELCOME TO YOUR CHATBOT")
print("YOU CAN ASK ME JUST NORMAL QUESTION NOW : OR TYPE 'bye' TO EXIT :")
 
question={
    'hello':"hey bro , how can i help you:",
    'how are you':"I m fine ",
    'who are you':"i am a bot to text with you",
    "motivate me":"they won't care untill you make it ",
    "happy":"i hope you will be happy like this always ",
    "can you tell me something about python":"you can get the notes online "
    ,"bye":"bye Thanks for using the bot "
}

def response(userinput):
    userinput=userinput.lower()
    for key in question:
        if key in userinput:
           return question[key]
    return"i m not able to answer the question yet : i m still learning:"

while True:

    user=input("type your question: ")
    reply= response(user)
    print("bot response:=",reply)

    if "bye" in user.lower():
        break   