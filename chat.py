from retriever import retrieve

state = {
    "role": "",
    "waiting_role": False,
    "waiting_exp": False
}


def get_chat_response(message):

    msg = message.strip()

    if "assessment" in msg.lower():

        state["waiting_role"] = True

        return {
            "reply": "What role are you hiring for?",
            "recommendations": [],
            "end": False
        }

    if state["waiting_role"]:

        state["role"] = msg

        state["waiting_role"] = False
        state["waiting_exp"] = True

        return {
            "reply": "How many years of experience does the candidate have?",
            "recommendations": [],
            "end": False
        }

    if state["waiting_exp"]:

        state["waiting_exp"] = False

        recs = retrieve(state["role"])

        return {
            "reply": "Here are the recommended assessments.",
            "recommendations": recs,
            "end": True
        }

    return {
        "reply": "Please type 'I need assessment' to begin.",
        "recommendations": [],
        "end": False
    }