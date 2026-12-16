from agent import tools

def execute_tool(tool_call):

    for selected_tool in tools:

        if selected_tool.name == tool_call["name"]:

            result = selected_tool.invoke(tool_call["args"])

            return result

    return "Tool not found."