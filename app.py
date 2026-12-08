from openai import OpenAI
from context import SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from dotenv import load_dotenv
from styles import CSS, JS, EXAMPLES
import gradio as gr

MODEL_NAME = "gpt-5.4-mini"

openai = OpenAI()

system = [{"role": "system", "content": SYSTEM_PROMPT}]

def chat(message, history):
  messages = system  + history + [{"role": "user", "content": message}]
  response = openai.chat.completions.create(
    model=MODEL_NAME,
    messages=messages,
    tools=tools
  )

  while response.choices[0].finish_reason == "tool_calls":
    message = response.choices[0].message
    tool_calls = message.tool_calls
    user_messages = [
      item["content"]
      for item in messages
      if item.get("role") == "user" and isinstance(item.get("content"), str)
    ]
    results = handle_tool_calls(tool_calls, user_messages)
    messages.append(message)
    messages.extend(results)
    response = openai.chat.completions.create(
      model=MODEL_NAME,
      messages=messages,
      tools=tools
    )
  return response.choices[0].message.content

if __name__ == "__main__":
  gr.ChatInterface(
    chat,
    examples=EXAMPLES,
    cache_examples=False,
    title="Shrouk's Digital Twin",
    description="This is a digital twin of Shrouk, an AI that can answer questions about her career, background, skills and experience.",
    chatbot=gr.Chatbot(show_label=False)
  ).launch(css=CSS,js=JS, theme=gr.themes.Base())