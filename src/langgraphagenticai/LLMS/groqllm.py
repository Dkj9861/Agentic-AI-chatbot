import os
import streamlit as st
from langchain.groq import ChatGroq

class GroqLLM:
    def __init__(self, user_contols_input):
        self.user_controls_input = user_contols_input

    def get_llm_model(self):
        selected_groq_model = self.user_controls_input.get("selected_groq_model")
        api_key = self.user_controls_input.get("GROQ_API_KEY")

        if not api_key:
            st.error("Error: GROQ API key is required.")
            return None

        try:
            model = ChatGroq(
                model=selected_groq_model,
                api_key=api_key
            )
            return model
        except Exception as e:
            st.error(f"Error initializing GROQ model: {e}")
            return model