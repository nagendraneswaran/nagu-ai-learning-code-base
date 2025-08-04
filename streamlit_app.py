import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()



if 'chat_history' not in st.session_state:
    st.session_state.chat_history =[AIMessage(content="Hello, I am a bot. How can I help you?")]

st.title(" Chatbot")


## conversion
for msg in st.session_state.chat_history:
    if isinstance(msg, HumanMessage):
        with st.chat_message("human"):
            st.markdown(msg.content)
    else:
        with st.chat_message("AI"):
            st.markdown(msg.content)

## get response from chat model
def get_response(user_question,chat_history):
    template = """
    You are a helpful assistant. Answer the following questions considering the history of the conversation:

    Chat history: {chat_history}

    User question: {user_question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    llm = init_chat_model(model = 'gemini-2.5-flash', model_provider= 'google_genai')
    chain = prompt | llm | StrOutputParser()
    
    return chain.stream({
        "chat_history" : chat_history
        ,"user_question" : user_question
    })
  
# def get_response(user_query, chat_history):

#     template = """
#     You are a helpful assistant. Answer the following questions considering the history of the conversation:

#     Chat history: {chat_history}

#     User question: {user_question}
#     """

#     prompt = ChatPromptTemplate.from_template(template)

#     llm = init_chat_model(model = 'gemini-2.5-flash', model_provider= 'google_genai') 
        
#     chain = prompt | llm | StrOutputParser()
    
#     return chain.stream({
#         "chat_history": chat_history,
#         "user_question": user_query
  #  })

    

user_msg = st.chat_input(" Ask Anything")
if user_msg is not None and  user_msg!="":
    st.session_state.chat_history.append(HumanMessage(user_msg))

with st.chat_message("Human"):
    st.markdown(user_msg)

with st.chat_message("AI"):
    ai_response_msg = st.write_stream(get_response(user_msg, st.session_state.chat_history))
    st.markdown(ai_response_msg)

st.session_state.chat_history.append(AIMessage(ai_response_msg))