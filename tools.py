from datetime import datetime

def get_current_time():
    """Read the local time from this computer."""
    return datetime.now().strftime("%H:%M:%S")

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current time from the user's computer.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
]

def execute_tool(name, arguments):
    """Validate a tool request and return text result"""
    # Only allowed tools can be requested
    if name != "get_current_time":
        return f"Error: unknown tool '{name}'."

    try:
        if arguments is None:
            arguments = {}

        if arguments:
            return "Error: get_current_time requires no arguments"

        return get_current_time()
    
    except Exception as exc:
        # Failed tool shoudl return an error
        return f"Error: tool execution failed"     
