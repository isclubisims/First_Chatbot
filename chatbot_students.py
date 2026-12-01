"""My first chatbot - ISC Club, Software department.
TODO map (the number = the step, the letter = the order inside the step):
    Step 1  Give it a personality  1a -> 1b              (messages list, then body)
    Step 2  One API call           2a -> 2b -> 2c -> 2d  (inside ask_llm)
    Step 3  The chat loop          3                     (bottom of the file)
    Step 4  Give it a memory       4a -> 4b -> 4c        (inside the loop)
"""
import os
import requests
from dotenv import load_dotenv     # new

load_dotenv()                      # new: reads the .env file


API_URL = "https://api.groq.com/openai/v1/chat/completions"  # the endpoint  
API_KEY = os.environ["GROQ_API_KEY"]                          # never hard-code your key!  
MODEL = "openai/gpt-oss-120b"  # if you get a 400/404 error, check the model name on the Groq console   

# The "system prompt" = the personality / the rules of the bot
messages = [
    # TODO 1a (Step 1): add the system message
    {"role": "system", 
     "content": "..."}
]

def ask_llm(history):
    """Send the history to the API and return the model's answer."""
    headers = {
        # TODO 2a (Step 2): authentication
        "Authorization": f"Bearer {...}",
        "Content-Type": "application/json",
    }
    body = {
        "model": MODEL,
        # TODO 2b (Step 2): the conversation   #   -> 
        "messages": ...,
        # TODO 1b (Step 1): creativity (0 = precise, 1 = creative) #   -> 
        "temperature": ...,
    }
    # TODO 2c (Step 2): send the POST request and store it in `response`
    response = requests.post(API_URL, headers=..., json=..., timeout=30)

    response.raise_for_status()          # raises an error if the HTTP code is not 2xx
    data = response.json()               # the answer is JSON

    # TODO 2d (Step 2): extract the text of the answer
    return data["choices"][0]["..."]["..."]

# STEP 2 test: uncomment the line below, run the file, then type quit (or comment it out again).

print("ISC chatbot ready! (type 'quit' to exit)")

# TODO 3a (Step 3): write the chat loop here
while True:
    user_input = input("...")
    if user_input.lower() in ("quit", "exit"):
        break

    # TODO 3b (Step 3): change the ask_llm call
    answer = ask_llm(messages + [{"role": "...", "content":...} ])


    # TODO 4a (Step 4): inside the loop, BEFORE calling ask_llm:
    #   add the user's message to `messages`
    #   -> messages.append({"role": "...", "content":...})
    #
    # TODO 4b (Step 4): change the ask_llm call -> send the WHOLE conversation
    #   -> answer = ask_llm(messages)
    #
    # TODO 4c (Step 4): inside the loop, AFTER getting the answer:
    #   add the bot's answer to `messages`
    #   -> messages.append({"role": "...", "content": ...})
    print("Bot:", answer)



