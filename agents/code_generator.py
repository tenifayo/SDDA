"""
Generates Python analysis code based on the user's query.
"""
from langchain_core.prompts import ChatPromptTemplate

from file_manager import load_data

# def get_column_names(state):
    
#     return state

def code_generator(state):
    df = load_data(r"C:\Users\TENIFAYO FAGBEMI\Documents\New folder\SDDA\data\shopping_behavior_data.csv")
    llm = state['llm']
    task = state['task']
    file_path = r"C:\Users\TENIFAYO FAGBEMI\Documents\New folder\SDDA\data\shopping_behavior_data.csv"
    column_names = df.columns.tolist()

    prompt = ChatPromptTemplate.from_template("""
    You are a data analyst agent. 
    Given the dataframe, df
    Generate clean, executable Python code to perform the following task:

    Task: {task}

    IMPORTANT: Use these exact column names from the CSV file:
    {column_names}
    

    Requirements:
    1. Use the exact column names as shown above
    2. Load the data from this file path:  {file_path}
    3. Return only executable Python code - — no explanations.
    4. Focus on data analysis tasks
    5. Assume you can use pandas and numpy.
    """)

    message = prompt.format(task=task, file_path = file_path, column_names = ', '.join(column_names))
    response = llm.invoke(message)
    code = response.content.strip()
    # state['code'] = code
    return {"code": code}


