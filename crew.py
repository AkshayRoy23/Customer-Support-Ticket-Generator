from crewai import Crew, Process
from tasks import (
    classify_ticket_task,
    generate_response_task,
    review_response_task
)

crew = Crew(
    agents=[
        classify_ticket_task.agent,
        generate_response_task.agent,
        review_response_task.agent
    ],
    tasks=[
        classify_ticket_task,
        generate_response_task,
        review_response_task
    ],
    process=Process.sequential,
    verbose=True
)
