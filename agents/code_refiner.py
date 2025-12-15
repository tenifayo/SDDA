"""
Refines faulty Python code using error message feedback.
"""
import re
# from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
# from dotenv import load_dotenv



# load_dotenv()
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, api_key=GROQ_API_KEY)

# file_path = 'data\shopping_behavior_data.csv'

def parse_error(trace: str):
    """
    Utility functions for parsing and formatting errors.
    """
    match = re.search(r"(\w+Error): (.+)", trace)
    if match:
        return match.group(1), match.group(2)
    return "UnknownError", trace



def code_refiner(state):
    llm = state["llm"]
    error_type, error_msg = parse_error(state["error"])

    prompt = ChatPromptTemplate.from_template("""
    The following Python code failed during execution.
    Error Type: {error_type}
    Error Message: {error_msg}

    Fix the code and return a corrected version.
    Do not add explanations, only valid Python code.

    Code:
    {code}
    """)

    message = prompt.format(error_type=error_type, error_msg=error_msg, code=state['code'])
    response = llm.invoke(message)
    state["code"] = response.content.strip()
    return state

# def code_refiner(needs_fix: bool, error_type: str = None, error_msg: str = None, code: str = None, context: dict = None):
#     if not needs_fix:
#         return {"code": code}

#     # llm = context["llm"]

#     prompt = ChatPromptTemplate.from_template("""
#     The following Python code failed during execution.
#     Error Type: {error_type}
#     Error Message: {error_msg}

#     Fix the code and return a corrected version.
#     Do not add explanations, only valid Python code.

#     Code:
#     {code}
#     """)

#     message = prompt.format(error_type=error_type, error_msg=error_msg, code=code)
#     response = llm.invoke(message)
#     print(response)
#     fixed_code = response.content.strip()
#     return {"code": fixed_code}


# if __name__ == "__main__":
#     task="What's the most common payment method"
#     context = {"llm": llm}
#     code = code_generator(task, context)
#     output1 = code_executor(code)
#     output = error_checker(output1)
#     print(output)
#     if output['needs_fix']:
#         output = code_refiner(output)
#         print(code_executor(output))
#     else:
#         print(final_answer(output))