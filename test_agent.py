from agent import llm_with_tools
from execute_tools import execute_tool

response = llm_with_tools.invoke(
    "Only check the delivery status of order 101."
)

for tool_call in response.tool_calls:

    result = execute_tool(tool_call)

    print("Tool Result:", result)