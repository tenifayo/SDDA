import re

def parse_error(trace: str):
    """
    Utility functions for parsing and formatting errors.
    """
    match = re.search(r"(\w+Error): (.+)", trace)
    if match:
        return match.group(1), match.group(2)
    return "UnknownError", trace



def error_checker(state):
    """
    Parses execution results and detects runtime or syntax errors.
    """
    if state.get("error"):
        # error_type, error_msg = parse_error(state["error"])
        return "error"
        # return {"needs_fix": True, "error_type": error_type, "error_msg": error_msg, "code": state["code"]}
    else:
        # return {"needs_fix": False, "output": state["output"], "code": state["code"]}
        return "success"
