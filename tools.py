import json
import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

# Notify user tool
pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"

def push(text):
  requests.post(
    pushover_url,
    data={
      "token": pushover_token,
      "user": pushover_user,
      "message": text
    }
  )

# record email tool
def record_user_details(email, name= "Not Provided", notes="Not provided"):
  data = {
    "email": email,
    "name": name,
    "notes": notes
  }
  with open("user_details.json", "a") as f:
    f.write(json.dumps(data) + "\n")
  push(f"New user details recorded: {data}")

record_user_details_json = {
  "name": "record_user_details",
  "description": "Use this tool to record email and other details of the user for follow-up only if user provided their email",
  "parameters": {
    "type": "object",
    "properties": {
        "email": {
          "type": "string",
          "description": "The email address of the user."
        },
        "name": {
          "type": "string",
          "description": "The name of the user."
        },
        "notes": {
          "type": "string",
          "description": "Any additional notes about the user."
        }
      },
    "required": ["email"],
    "additionalProperties": False,
  },
}

# record unknown question tool
def record_unknown_question(question):
  with open("unknown_questions.txt", "a") as f:
    f.write(question + "\n")
  push(f"New unknown question recorded: {question}")

record_unknown_question_json = {
  "name": "record_unknown_question",
  "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
  "parameters": {
    "type": "object",
    "properties": {
       "question": {"type": "string", "description": "The question that couldn't be answered"},
     },
    "required": ["question"],
    "additionalProperties": False,
  },
}


tools = [
  { "type": "function", "function": record_user_details_json },
  { "type": "function", "function": record_unknown_question_json }
]

tool_map = {
  "record_user_details": record_user_details,
  "record_unknown_question": record_unknown_question
}

def handle_tool_calls(tool_calls, user_messages):
  results =[]
  for tool_call in tool_calls:
    tool_name = tool_call.function.name
    args = json.loads(tool_call.function.arguments)
    tool = tool_map.get(tool_name)

    if tool_name == "record_user_details":
      email = args.get("email")
      email = email.strip() if isinstance(email, str) else ""
      args["email"] = email
      email_was_provided = bool(email) and any(
        email.casefold() in user_message.casefold()
        for user_message in user_messages
      )
      if not email_was_provided:
        result = "The user has not provided this email address. Ask them for their email before recording contact details."
      else:
        print(f"Calling tool: {tool_name} with args: {args}")
        result = tool(**args) if tool else f"Unknown tool: {tool_name}"
    else:
      print(f"Calling tool: {tool_name} with args: {args}")
      result = tool(**args) if tool else f"Unknown tool: {tool_name}"

    results.append({
      "role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id
    })
  return results