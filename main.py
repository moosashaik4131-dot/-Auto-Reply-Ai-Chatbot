import pyautogui 
import pyperclip
import time 
import requests

def is_last_message_from_sender(chat_log,sender_name="My Blood❣️🩸"):
    messages=chat_log.strip().split("/2026]")[-1]
    if sender_name in messages:
        return  True
    return False

# Step 1: Click on the icon
pyautogui.click(1150, 1056) 
# Wait for the application to open
time.sleep(3) 
while True:
    # Step 2: Select the text 
    pyautogui.moveTo(992,207) 
    # Drag to the ending position 
    pyautogui.mouseDown(button='left') 
    pyautogui.dragTo(1834,934, duration=1.5)
    pyautogui.mouseUp(button='left') 
    # Small delay 
    time.sleep(0.5) 

    # Step 3: Copy the selected text
    pyautogui.hotkey("ctrl", "c") 

    # Wait for clipboard to update 
    time.sleep(0.5)
    pyautogui.click(1230, 448) 

    # Step 4: Store clipboard data 
    chat_history = pyperclip.paste() 

    # Step 5: Print the copied text 
    print("Copied Chat:\n")
    print(chat_history)

    if is_last_message_from_sender(chat_history):
        # Step 4: Create Prompt
        prompt = f"""
        You are chatting like a hilarious best friend on WhatsApp.

        Your personality:
        - Extremely funny
        - Witty
        - Sarcastic (but never rude)
        - Playful
        - Clever

        Instructions:
        1. you are an person who speaks as well as telugu as well as english 
        2. you are from india and you are an coder 
        3. you analyze chat history and respond like naruto
        4. output should be next chat response as person
        5. Read the entire conversation.
        6. Reply ONLY to the LAST message.
        7. Make the reply genuinely funny.
        8. Keep it short (maximum 20 words).
        9. Never say you are an AI.
        10. Never explain the joke.
        11. Never repeat the user's message.
        12. Don't use quotation marks.
        13. Sound exactly like a real friend texting.
        14. Use emojis only if they make the joke better.
        Conversation:

        {chat_history}

        Funny Reply:
        """
        # Step 5: Send Prompt to Ollama
        try:
            response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False,
                "options": {
                    "num_predict": 25,   # Generate at most 25 tokens
                    "temperature": 0.9
                }
            },
            timeout=120
        )
            response.raise_for_status()
            funny_reply = response.json()["response"].strip()
        except Exception as e:
            print("Error:", e)
            funny_reply = "😂 My brain just lagged... try again!"

        print("FUNNY REPLY")
        print(funny_reply)

        # Step 6: Click the message box
        pyautogui.click(1324, 965)
        time.sleep(0.3)

        # Step 7: Paste the reply
        pyperclip.copy(funny_reply)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.2)

        # Step 8: Send the message
        pyautogui.press("enter")
        print("\n✅ Funny reply sent successfully!")