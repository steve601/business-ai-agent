# input_parser.py - Responsible for parsing and structuring user input into a consistent format for the business pipeline. This module uses an LLM (ChatGroq) to extract key information such as the business topic and location from the user's natural language input. It also includes a fallback parsing method in case the LLM fails to produce valid output, ensuring that we can still attempt to extract useful information from the input even in edge cases.
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser # Added this
from dotenv import load_dotenv
import os

load_dotenv()

class InputParser:
    def __init__(self):
        self.model = ChatGroq(
            model="llama-3.1-8b-instant", 
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0,
            model_kwargs={"response_format": {"type": "json_object"}} 
        )
        self.parser = JsonOutputParser()

        self.prompt = ChatPromptTemplate.from_template("""
            Extract structured data from the user input into JSON format.
            
            USER INPUT: {user_input}

            Expected JSON Structure:
            {{
                "topic": "the business idea or industry",
                "location": "the place mentioned or null"
            }}
            
            Rule: If the topic is missing or unclear, use "general business idea".
            """)

    def structure_user_input(self, user_input: str) -> dict:
        try:
            chain = self.prompt | self.model | self.parser
            parsed = chain.invoke({"user_input": user_input})

            topic = parsed.get("topic", "general business idea")
            location = parsed.get("location")

            if not topic or topic.strip() in ["", "null"]:
                raise ValueError("LLM returned empty topic")

            return {
                "topic": topic.strip(),
                "location": location.strip() if (location and isinstance(location, str)) else None
            }

        except Exception as e:
            print(f"❌ INPUT PARSER FAILED: {e}")
            return self._fallback_parse(user_input)
    
    def _fallback_parse(self, user_input: str) -> dict:
        text = user_input.lower()
        if " in " in text:
            parts = text.split(" in ")
            return {"topic": parts[0].strip(), "location": parts[1].strip()}
        return {"topic": text.strip(), "location": None}