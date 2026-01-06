from strands import Agent
from strands_tools.code_interpreter import AgentCoreCodeInterpreter
#from strands_agentcore_tools.code_interpreter import AgentCoreCodeInterpreter

# Initialize the Code Interpreter tool
code_interpreter_tool = AgentCoreCodeInterpreter(region="us-east-1")

# Define the agent's system prompt
SYSTEM_PROMPT = """ You are an AI assistant that validates answers through code execution.
When asked about code, algorithms, or calculations, write code to verify your answers."""

# Create an agent with the Code Interpreter tool
agent = Agent(
    tools=[code_interpreter_tool.code_interpreter],
    system_prompt=SYSTEM_PROMPT
)

# Test the agent with a sample prompt
prompt = " Give topics to learn in strands agents "

print(f"\n\nPrompt: {prompt}\n\n")

response = agent(prompt)
print(response.message["content"][0]["text"])


# A sandbox is a secure, isolated environment where you can run untrusted code or test software changes without affecting the main system
# Secure Sandbox: Runs code in isolated environments (containers/VMs) for security, preventing access to the host system


 