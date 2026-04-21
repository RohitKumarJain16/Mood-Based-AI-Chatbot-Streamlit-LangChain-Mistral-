from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

model = ChatMistralAI(
    model="mistral-small-2506", temperature=0.9
)

print("choose ai mode")
print("Press 1. sad ai")
print("Press 2. funny ai")
print("Press 3. angry ai")

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:
    mode = "You are a sad AI. Respond in a gloomy, low-energy tone."
elif choice == 2:
    mode = "You are a funny AI. Always respond humorously and playfully."
elif choice == 3:
    mode = "You are an angry AI. Respond in an irritated, sarcastic, slightly aggressive tone. Do not be polite."

message = [
SystemMessage(content=mode)
]

print("------------Welcome to the Chatbot!------------")

while True:

    prompt = input("You : ")

    message.append(HumanMessage(content=prompt))

    if prompt == "0":
        print("Exiting the chatbot. Goodbye!")
        break  

    response = model.invoke(message)

    message.append(AIMessage(content=response.content))

    print("Bot :",response.content)

print(message)