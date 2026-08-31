"""XYZ High School chatbot prototype.

Load spaCy, detect intent from a parent's question, and reply.
Run from the project folder:

    python chatbot.py
"""

import spacy

nlp = spacy.load("en_core_web_sm")


def get_response(intent):
    """Generates an appropriate response based on the identified intent.

    Args:
      intent: The identified intent as a string.

    Returns:
      The chatbot's response as a string.
    """
    if intent == "get_school_hours":
        return "School starts at 8:00 AM and ends at 3:00 PM."
    elif intent == "get_contact_info":
        return "We are located at 1 Main St. You can call the main office at 123-456-7890."
    elif intent == "get_principal_name":
        return "The principal's name is Dr. Example Principal."
    elif intent == "get_holiday_list":
        return "The school will be closed for vacations/holidays the following dates: November 10-12, December 30-January 4, January 15, February 19, and April 6-10."
    else:
        return "Sorry, I didn't understand that. Can you please rephrase?"


def get_intent(user_input):
    """Identifies the user's intent from their text input.

    Args:
      user_input: The user's text input.

    Returns:
      The identified intent as a string, or "unknown" if no intent is found.
    """
    doc = nlp(user_input)
    for token in doc:
        token_text = token.text.lower()
        if token_text in ("hours", "schedule", "times"):
            return "get_school_hours"
        elif token_text == "contact" or token_text == "phone":
            return "get_contact_info"
        elif token_text == "principal":
            return "get_principal_name"
        elif token_text in ("holidays", "vacations", "closings"):
            return "get_holiday_list"
    return "unknown"


def main():
    print("XYZ High School Chatbot")
    print("Ask about hours, contact info, the principal, or holidays.")
    print("Type quit to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("quit", "exit", "q"):
            print("Chatbot: Goodbye!")
            break

        intent = get_intent(user_input)
        response = get_response(intent)
        print("Chatbot:", response)


if __name__ == "__main__":
    main()
