from dotenv import load_dotenv

load_dotenv() #load all the environment variables from .env file
import streamlit as st
import os
import sqlite3

import google.generativeai as genai

genai.configure(api_key=os.getenv("GENAI_API_KEY"))

def get_gemini_response(question, prompt):
    model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")
    response = model.generate_content([prompt[0], question])
    return response.text

def read_sql_query(query, db):
    print("**** Executing query: ", query)
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    result = cursor.execute(query).fetchall()
    connection.commit()
    connection.close()
    print("**** Query result: ", result)
    return result    

prompts = ["""You are a helpful assistant for answering questions related to students data.
The data is stored in a SQL database with the following schema:
CREATE TABLE IF NOT EXISTS student (
    NAME VARCHAR(255) NOT NULL,
    CLASS VARCHAR(255) NOT NULL,
    SECTION VARCHAR(255) NOT NULL,
    MARKS INT NOT NULL
);

Follow this guidelines when generating SQL query:
1. Always generate SQL query in the format: SELECT * FROM student WHERE condition
2. Generate only sql query, do not add any other text in the response.
3. If query involves filtering, use where clause with appropriate conditions.


Now, generate an SQL query for the given question.
"""
]

#streamlit app
st.set_page_config(page_title="Student Data Query App", page_icon=":student:", layout="wide")
st.image("logo.jpeg", width=200)
st.markdown("# Student Data Query App")
st.markdown("Ask any question related to the students data and get the answer instantly!")

question = st.text_input("Enter your question here:", key="input")
submit = st.button("Generate sql query")

if(submit):
    response = get_gemini_response(question, prompts)
    print("Gemini res: ", response)
    res = read_sql_query(response, "student.db")
    st.subheader("Answer:")
    for row in res:
        print(row)
        st.header(row)



