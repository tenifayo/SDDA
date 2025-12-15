"""
main_agent.py — Orchestrates the Self-Debugging Data Analyst
via LangGraph (GroqCloud-powered).
"""

import os
from typing import TypedDict, Optional, List
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from loguru import logger
from langchain_groq import ChatGroq

from code_generator import code_generator
from code_executor import code_executor
from error_checker import error_checker
from code_refiner import code_refiner
from final_answer import final_answer

# ----------------------------------
# 🔧 Load environment and initialize
# ----------------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, api_key=GROQ_API_KEY)

#Define state schema
class AgentState(TypedDict):
    column_names: List[str] 
    task: str
    llm: Optional[object]             
    code: Optional[str]
    output: Optional[str]
    error: Optional[str]
    image: Optional[str]
    final_answer: Optional[str]

# Define your graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("Code_Generator", code_generator)
workflow.add_node("Code_Executor", code_executor)
workflow.add_node("Error_Checker", error_checker)
workflow.add_node("Code_Refiner", code_refiner)
workflow.add_node("Final_Answer", final_answer)

# Add edges
workflow.add_edge("Code_Generator", "Code_Executor")
workflow.add_conditional_edges(
    "Code_Executor",
    error_checker,
    {
        "error": "Code_Refiner",
        "success": "Final_Answer"
    }
)
workflow.add_edge("Code_Refiner", "Code_Executor")  # loop back

workflow.add_edge("Final_Answer", END)
workflow.set_entry_point("Code_Generator")

# Compile
main_agent = workflow.compile()

# ----------------------------------
# 🚀 Main
# ----------------------------------
def main():
    task = "What is the average age of the female customers in Alabama "
    

    logger.info("Starting Self-Debugging Analyst Agent...")
    state={"task":task, "llm":llm}
    result = main_agent.invoke(input=state)

    print("\n✅ Final Output:")
    # print(result["code"])
    print(result["final_answer"])


if __name__ == "__main__":
    main()




# """
# main_agent.py
# -------------
# Self-Debugging Data Analyst Agent 📊
# Flow for Automated Data Analysis, Visualization, and Self-Correction

# This agent executes natural-language data analysis requests:
# e.g. “Load the sales_data.csv file. Plot Revenue vs Month and compute the average Profit Margin.”

# If an error occurs (e.g. KeyError, ValueError, SyntaxError), it automatically
# analyzes the traceback, refines the code, and re-executes it — until success.
# """

# # ┌────────────────────────────────────────────────────────────────────────────┐
# # │                             ASCII FLOW DIAGRAM                            │
# # └────────────────────────────────────────────────────────────────────────────┘
# """
#                 ┌──────────────────────────────────────┐
#                 │           USER QUERY                 │
#                 │ e.g. “Plot Revenue vs Month”         │
#                 └──────────────────────────────────────┘
#                                 │
#                                 ▼
#                 ┌──────────────────────────────────────┐
#                 │         CODE GENERATOR NODE          │
#                 │ (LLM generates Python code)          │
#                 └──────────────────────────────────────┘
#                                 │
#                                 ▼
#                 ┌──────────────────────────────────────┐
#                 │         CODE EXECUTOR NODE           │
#                 │ (Runs code securely in sandbox)      │
#                 └──────────────────────────────────────┘
#                                 │
#                                 ▼
#                 ┌──────────────────────────────────────┐
#                 │          ERROR CHECKER NODE          │
#                 │ (Parses traceback if execution fails)│
#                 └──────────────────────────────────────┘
#                      │                   │
#           ┌──────────┘                   └───────────────┐
#           │                                              │
#           ▼                                              ▼
# ┌──────────────────────────────┐          ┌──────────────────────────────┐
# │  CODE REFINER NODE           │◀────────▶│    FINAL ANSWER NODE         │
# │  (Fixes code using traceback │          │ (Returns plots or summaries) │
# │   and re-submits to executor)│          └──────────────────────────────┘
# └──────────────────────────────┘
# """

# #                           CODE IMPLEMENTATION                           


# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langgraph.graph import StateGraph, END
# from langchain_core.messages import HumanMessage
# from pydantic import BaseModel


# llm = ChatGroq(
#     model="llama3-70b-8192",  # or 'mixtral-8x7b'
#     temperature=0.2,
#     max_tokens=2048
# )

# # STATE DEFINITION
# class AgentState(BaseModel): 
#     query: str                 # User query
#     code: str = None           # Generated Python code
#     output: str = None         # Result of execution
#     error: str = None          # Traceback (if any)
#     retry_count: int = 0       # Self-correction loop counter


# # NODE FUNCTIONS

# def code_generator(state: AgentState):
#     """LLM generates Python code for the user's analytical request."""
#     # llm = state["llm"]
#     query = state["query"]

#     prompt = f"""
#     You are a data analyst. Generate clean, executable Python code to:
#     {query}

#     Requirements:
#     - Use pandas, matplotlib, or seaborn
#     - The data file will be located in the 'data/' folder.
#     - Only output code — no explanations.
#     - Do not use input() or interactive prompts
#     """

#     code = llm.invoke([HumanMessage(content=prompt)]).content
#     state["code"] = code
#     return "code_executor"


# def code_executor(state: AgentState):
#     """Executes Python code securely and captures output or errors."""
#     try:
#         exec_globals = {}
#         exec(state["code"], exec_globals)
#         state["output"] = exec_globals.get("output", "Execution successful.")
#         state["error"] = None
#         return "final_answer"

#     except Exception as e:
#         import traceback
#         state["error"] = traceback.format_exc()
#         return "error_checker"


# def error_checker(state: AgentState):
#     """Analyzes the error and decides if we should retry."""
#     if state["retry_count"] >= 3:
#         state["output"] = f"Failed after 3 retries.\nLast error:\n{state['error']}"
#         return "final_answer"
#     else:
#         return "code_refiner"


# def code_refiner(state: AgentState):
#     """Uses LLM to fix code based on the traceback and retry."""
#     # llm = state["llm"]
#     fix_prompt = f"""
#     The following code failed:

#     Code:
#     {state['code']}

#     Error:
#     {state['error']}

#     Please correct the code and output the fixed version.
#     """

#     new_code = llm.invoke([HumanMessage(content=fix_prompt)]).content
#     state["code"] = new_code
#     state["retry_count"] += 1
#     return "code_executor"


# def final_answer(state: AgentState):
#     """Final output to the user after successful execution or max retries."""
#     print("=== FINAL RESULT ===")
#     print(state["output"])
#     return END


# # BUILD THE GRAPH

# def build_graph():
#     g = StateGraph(AgentState)

#     g.add_node("code_generator", code_generator)
#     g.add_node("code_executor", code_executor)
#     g.add_node("error_checker", error_checker)
#     g.add_node("code_refiner", code_refiner)
#     g.add_node("final_answer", final_answer)

#     # Define flow
#     g.add_edge("code_generator", "code_executor")
#     g.add_conditional_edges("code_executor", lambda s: "error_checker" if s["error"] else "final_answer")
#     g.add_conditional_edges("error_checker", lambda s: "code_refiner" if s["retry_count"] < 3 else "final_answer")
#     g.add_edge("code_refiner", "code_executor")

#     g.set_entry_point("code_generator")
#     g.set_finish_point("final_answer")
#     return g


# if __name__ == "__main__":
#     graph = build_graph()
#     state = {"query": "Load 'sales_data.csv' and plot Revenue vs Month, then compute average Profit Margin."}
#     result = graph.invoke(state)
