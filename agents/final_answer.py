# """
# Final node — returns the successful output or visualization.
# """
# from loguru import logger
# def final_answer(state):
#     llm = state['llm']
#     if state.get("output"):
#         logger.info("✅ Analysis Complete")
#         return state
#     else:
#         logger.info("❌ Failed after multiple retries:")
#         return state


"""
final_answer.py
---------------
This node parses the output from the code executor and returns
a human-readable explanation using the LLM.
"""

from loguru import logger


def final_answer(state):
    """
    Uses the LLM to interpret the code execution output
    and generate a natural-language summary.
    """

    llm = state.get("llm")
    query = state.get("task")
    output = state.get("output")
    image = state.get("image")

    system_prompt = (
        "You are an expert data analyst. "
        "Your job is to interpret the execution output from Python code "
        "and provide a clear, concise explanation in natural language. "
        "If a plot or chart was produced, mention what it likely shows. "
        "If numerical statistics are given, summarize the insights clearly."
    )

    user_prompt = f"""
            User Query: {query}

            Execution Output:
            {output if output else "[No printed output]"}

            Plot:
            {"✅ A plot was generated (image attached internally)" if image else "❌ No plot produced"}

            Respond in a clear and concise sentence.
            """

    try:
        response = llm.invoke(
            [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ]
        )

        summary = response.content if hasattr(response, "content") else str(response)
        state["final_answer"] = summary
        logger.info("✅ Analysis complete.")

    except Exception as e:
        logger.error(f"Final answer generation failed: {e}")
        state["final_answer"] = (
            f"⚠️ Error while generating summary: {str(e)}"
        )

    return state

