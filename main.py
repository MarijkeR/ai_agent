import os
from dotenv import load_dotenv
from openai import OpenAI
import argparse
from prompts import system_prompt
from functions.call_function import available_functions, call_function
from config import MAX_ITERATIONS
import sys

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    if api_key == None:
        raise RuntimeError("no api key found")
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
   
    for iteration in range(MAX_ITERATIONS):
        response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions
        )
    
        message = response.choices[0].message
        messages.append(message)
        
        if response.usage == None:
            raise RuntimeError("API request failed")

        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        if response.choices[0].message.content != None:
            print(f"Response: {response.choices[0].message.content}")
        if response.choices[0].message.tool_calls != None:
            for tool_call in response.choices[0].message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
            
                if args.verbose == True:
                    print(f"-> {result_message['content']}")
                
                iteration += 1
                if iteration == MAX_ITERATIONS:
                    sys.exit("Max iterations reached")
        else:
            break

if __name__ == "__main__":
    main()
