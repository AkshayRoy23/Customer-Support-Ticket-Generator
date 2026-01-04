from crewai import Task
from agents import (
    ticket_classifier_agent,
    support_response_agent,
    quality_check_agent
)

classify_ticket_task = Task(
    description=(
        "Analyze the customer ticket: {ticket}. "
        "Identify the issue category (billing, technical, delivery, general) "
        "and priority (low, medium, high)."
    ),
    expected_output="Ticket category and priority.",
    agent=ticket_classifier_agent
)

generate_response_task = Task(
    description=(
        "Generate a polite and clear response for the customer ticket "
        "based on the classification."
    ),
    expected_output="Customer support reply.",
    agent=support_response_agent,
    context=[classify_ticket_task]
)

review_response_task = Task(
    description=(
        "Review the response for grammar, tone, and professionalism. "
        "Improve if required."
    ),
    expected_output="Final reviewed customer response.",
    agent=quality_check_agent,
    context=[generate_response_task],
    output_file="output/support_reply.md"
)
