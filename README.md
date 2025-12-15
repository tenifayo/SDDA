## Self-Debugging Data Analyst (SDDA)

SDDA is an AI-powered data analysis assistant built with Streamlit, LangGraph, and Groq. Upload a CSV or Excel file, ask a question in natural language, and the agent will generate, execute, debug, and refine Python code until it can return a clear answer (and plots when useful).

---

## What It Does
- Conversationally answers questions about your uploaded datasets
- Generates and runs Python analysis code on the fly
- Self-diagnoses and fixes its own errors through iterative refinement
- Returns human-readable explanations and optional visualizations

---

## How It Works
- Agent loop: Code_Generator -> Code_Executor -> (Error_Checker -> Code_Refiner)* -> Final_Answer
- State: Tracks task, dataset path, inferred columns, generated code, execution output, errors, plots, and final answer.
- Behavior: Keeps iterating until it succeeds or converges on a best-effort result.

---

## Components
- sdda.py - Streamlit UI for the self-debugging analyst
- analysis_page.py - Data overview and chat-style analysis page
- agents/mainagent.py - LangGraph wiring for the workflow
- agents/code_generator.py - LLM-driven code synthesis
- agents/code_executor.py - Executes generated Python safely
- agents/error_checker.py - Interprets execution results and exceptions
- agents/code_refiner.py - Iterative repair of failing code
- agents/final_answer.py - User-facing response and plot handling

- data/ - Example dataset and upload target



## Example Questions You Can Ask
- "What is the average age of customers by region?"
- "Plot the distribution of total spending."
- "Which features correlate most with purchase frequency?"
- "Are there significant differences between male and female customers?"

---

## Why It Matters
- Reduces manual "write -> run -> debug -> fix" cycles for analysts
- Enables non-technical users to explore data conversationally
- Produces concise answers and visuals without exposing internal code by default
