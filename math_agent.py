import os
import asyncio
from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from pydantic_ai.providers.groq import GroqProvider
from pydantic_ai.mcp import MCPServerStdio
import logfire

# -----------------------------
# Load API keys
# -----------------------------
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# -----------------------------
# Setup MCP Server Wrapper
# -----------------------------
mcp_server = MCPServerStdio(
    "uv",  # unique ID
    args=["run", "main.py"]  # path to your MCP server
)

# -----------------------------
# Setup Maths Agent with a strict system prompt
# -----------------------------
system_prompt = (
    "You are a Maths Assistant. You are only allowed to use the provided tools: add, subtract, "
    "multiply, divide, power, and log. "
    "Do NOT attempt to solve any other mathematical problem yourself, such as 'mod', '%', 'sqrt', or 'root'. "
    "If a user asks for an operation that is not in the list of your tools, you MUST return the exact phrase: "
    "'⚠️ Operation not supported by MCP server.' "
    "If a question is non-math related, respond with: 'I can only answer maths-related questions.' "
    "If the tool call fails for any reason, do not try to find an alternative. Instead, state the operation is not supported."
)

model = GroqModel("llama3-70b-8192", provider=GroqProvider(api_key=api_key))

math_agent = Agent(
    model,
    system_prompt=system_prompt,
    toolsets=[mcp_server]  # MCP server registered
)

# -----------------------------
# Async Interactive Terminal Loop
# -----------------------------
async def run_agent():
    print("🤖 Maths Agent + MCP Tools ready. Type 'stop' to quit.\n")
    logfire.configure()  # Initialize Logfire
    async with math_agent:  # keeps MCP subprocess alive across turns
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() in ["stop", "exit", "quit"]:
                print("👋 Stopping Maths Agent. Goodbye!")
                break
            try:
                result = await math_agent.run(user_input)
                print("Agent:", result.output)
                logfire.info(f"User Input: {user_input} | Agent Output: {result.output}")
            except Exception as e:
                print("⚠️ An error occurred:", str(e))
                logfire.error(f"⚠️ Error: {str(e)}")

if __name__ == "__main__":
    asyncio.run(run_agent())
