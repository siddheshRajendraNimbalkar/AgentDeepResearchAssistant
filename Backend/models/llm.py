from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
import os

load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME")
BASE_URL = os.getenv("BASE_URL")
TEMPERATURE = float(os.getenv("TEMPERATURE"))

IS_OPENAI_API_KEY = os.getenv("IS_OPENAI_API_KEY").lower() == "true"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL")


class LLMFactory:

    @staticmethod
    def get_llm():
        if IS_OPENAI_API_KEY:
            return ChatOpenAI(
                model=OPENAI_MODEL, 
                temperature=TEMPERATURE, 
                openai_api_key=OPENAI_API_KEY)
        return ChatOllama(
            model=MODEL_NAME, 
            temperature=TEMPERATURE, 
            base_url=BASE_URL
            )
    
    @staticmethod
    def planner_llm():
        if IS_OPENAI_API_KEY:
            return ChatOpenAI(
                model=OPENAI_MODEL, 
                temperature=TEMPERATURE, 
                openai_api_key=OPENAI_API_KEY)
        return ChatOllama(
            model=MODEL_NAME, 
            temperature=TEMPERATURE, 
            base_url=BASE_URL
            )
    
    @staticmethod
    def planner_llm():
        if IS_OPENAI_API_KEY:
            return ChatOpenAI(
                model=OPENAI_MODEL, 
                temperature=TEMPERATURE, 
                openai_api_key=OPENAI_API_KEY)
        return ChatOllama(
            model=MODEL_NAME, 
            temperature=TEMPERATURE, 
            base_url=BASE_URL
            )
    
    @staticmethod
    def writer_llm():
        if IS_OPENAI_API_KEY:
            return ChatOpenAI(model=OPENAI_MODEL, temperature=TEMPERATURE, openai_api_key=OPENAI_API_KEY)
        return ChatOllama(model=MODEL_NAME, temperature=TEMPERATURE, base_url=BASE_URL)
    
    @staticmethod
    def reflector_llm():
        if IS_OPENAI_API_KEY:
            return ChatOpenAI(model=OPENAI_MODEL, temperature=TEMPERATURE, openai_api_key=OPENAI_API_KEY)
        return ChatOllama(model=MODEL_NAME, temperature=TEMPERATURE, base_url=BASE_URL)