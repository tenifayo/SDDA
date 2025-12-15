"""
main_agent.py — Orchestrates the Self-Debugging Data Analyst
via LangGraph.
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
    data_path: str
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
    file_path = r"C:\Users\TENIFAYO FAGBEMI\Documents\New folder\SDDA\data\shopping_behavior_data.csv"

    logger.info("Starting Self-Debugging Analyst Agent...")
    state={"task":task, 
           "llm":llm,
           "data_path":file_path}
    result = main_agent.invoke(input=state)

    print("\n✅ Final Output:")
    print(result["final_answer"])


if __name__ == "__main__":
    main()





