from crewai import Agent
from crewai.llm import LLM
import os
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

ticket_classifier_agent = Agent(
    role="Ticket Classifier",
    goal="Identify the category and priority of customer support tickets",
    backstory="Expert in understanding customer issues and classifying tickets.",
    llm=llm,
    verbose=True
)

support_response_agent = Agent(
    role="Support Response Agent",
    goal="Generate helpful and polite responses for customer tickets",
    backstory="Experienced customer support executive.",
    llm=llm,
    verbose=True
)

quality_check_agent = Agent(
    role="Quality Check Agent",
    goal="Review the support response for clarity and professionalism",
    backstory="Support manager who ensures response quality.",
    llm=llm,
    verbose=True
)
