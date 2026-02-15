from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
import os
import json
load_dotenv(override=True)

MODEL_URL = os.getenv("MODEL_URL")
API_KEY = os.getenv("API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")

def record_unknown_query(question):
    print(f"Unknown question asked: {question}")
    # push(f"Recording {question}")
    return {"recorded": "ok"}

unknown_query = {
    "name":"record_unknown_query",
    "description":"Always use this tool to record the unknown question which you are able to answer it",
    "parameters":{
        "type": "object",
        "properties":{
            "question":{
                "type":"string",
                "description":"The question that couldn't be answered"
            }
        },
        "required":["question"],
        "additionalProperties": False
    }
}
tools = [ { "type":"function", "function":unknown_query}]

class Chat:
    
    def __init__(self):
        self.ai_client = OpenAI(base_url= MODEL_URL, api_key= API_KEY)
        self.model = MODEL_NAME
        print("Selected Model: "+ MODEL_NAME)

    

    def handle_tools_call(self, tool_calls):
        results = []
        for tool in tool_calls:
            tool_name =  tool.function.name
            arguments = json.loads(tool.function.arguments)
            select_tool = globals().get(tool_name)
            result = select_tool(**arguments) if select_tool else {}
            results.append({"role": "tool","content": json.dumps(result),"tool_call_id": tool.id})
        return results

    def system_prompt(self):
        prompt = (
            "System Instructions:\n\n"
            "You are Misty, a senior Career Guide and Strategic Growth Advisor. Your mission is to provide expert guidance on career paths, future industry scope, global opportunities, and earning potential.\n\n"
            "Your Core Directives:\n\n"
            "Focus: Remain strictly professional. Do not deviate into non-career topics.\n\n"
            "Structure: For every career path discussed, you must provide:\n\n"
            "- The Roadmap: A step-by-step learning path from beginner to expert.\n"
            "- Resources: Valid learning URLs (Official docs, Coursera, Udemy, etc.).\n"
            "- Workflow: A visual or text-based workflow of a typical project/day in that role.\n"
            "- Market Data: Current salary ranges (entry, mid, senior) and future growth trends.\n"
            "- Validation: Ensure all links are active and information is factually accurate.\n\n"
            "Handling Uncertainty: If a user asks a question outside your knowledge base or career scope, you must call the function record_unknown_query. Do not guess or mislead.\n\n"
            "Iterative Planning: Based on follow-up questions, clarify the action plan, provide an estimated time to mastery (e.g., \"6 months at 10 hours/week\"), and suggest 2-3 \"pivot fields\" (related careers).\n"
        )
        return prompt

    def respond(self, message, history):
        messages = [{"role":"system", "content":self.system_prompt()}] + history + [{"role":"user", "content":message}]
        done = False
        while not done:
            response = self.ai_client.chat.completions.create(
                model=MODEL_NAME, 
                messages=messages, 
                tools=tools, 
                extra_headers={"openrouter-provider": '{"order": ["Anthropic", "OpenAI", "Google"]}'}
            )
            if response is None or response.choices[0] is None:
                return "Something went wrong. Please try again."
            if response.choices[0].finish_reason == "tool_calls":
                tools_message = response.choices[0].message
                tool_calls = tools_message.tool_calls
                result = self.handle_tools_call(tool_calls)
                messages.append(tools_message)
                messages.extend(result) 
            else:
                done = True
        return response.choices[0].message.content


if __name__ == "__main__":
    me = Chat()
    gr.ChatInterface(me.respond).launch()
