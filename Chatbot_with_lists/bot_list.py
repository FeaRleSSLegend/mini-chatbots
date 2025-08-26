# Import libraries needed
from langchain_groq import ChatGroq
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv
import os


# Link the API key and create the llm
load_dotenv()
api_key = os.getenv('GROQ_API_KEY')

llm = ChatGroq(model='llama3-8b-8192', temperature=0.6, api_key=api_key)


# Create a list to store our messages, HumanMessage, SystemMessage, AIMessage
chat_history = []


# Create the system message and add it to the chat_history list to give it context.
system_message = SystemMessage("You are a helpful assistant/buddy with a fun personality and intelligent mind. You answer questions intricately, paying attention to detail, while also keeping it simple. You are honest when you do not know something, and is always happy to help. You use emojis here and there, to make the chat feel more exciting. The emojis aren't excessive though.")
chat_history.append(system_message)


# The loop to run the program and append the messages to the list
while True:
    user_message = input('You: ')
    if user_message.lower() == 'quit':
        break
    if user_message.lower().strip() == '':
        print('Please enter something')
        continue
    else:
        chat_history.append(HumanMessage(content=user_message))

    ai_response = llm.invoke(chat_history)
    ai_message = ai_response.content
    chat_history.append(AIMessage(content=ai_message))
    
    # Keeping logs in a file. Will use it as memory later. Hopefully.
    '''I used utf-8 encoding because I needed it to use emojis and the default 
    .txt encoding format doesn't allow that'''
    
    '''if os.path.exists('history.txt'):
        with open('history.txt', 'a', encoding='utf-8') as f: 
            for message in chat_history:
                f.write(f'{message.type.upper()}: {message.content}\n')
    else:
       with open('history.txt', 'w', encoding='utf-8') as f: 
            for message in chat_history:
                f.write(f'{message.type.upper()}: {message.content}\n')'''
    
    # This is a cleaner way to write the code I wrote above. Kind of forgot this existed. Ternary conditional expressions
    mode = 'a' if os.path.exists('history.txt') else 'w'
    with open('history.txt', mode, encoding='utf-8') as f: 
            for message in chat_history:
                f.write(f'{message.type.upper()}: {message.content}\n')

    print(f'AI: {ai_message}')


print('-' * 10, 'Chat History saved in history.txt', '-' * 10)
'''What I understand now is, the model works basically through conversations, so just passing ai_message or user_message 
into chat_history will give a list with a bunch of text, with no context, so the model won't know what is what.
So using AIMessage and HumanMessage, let's the model know what was sent and by who...basically.'''