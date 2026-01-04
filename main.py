from crew import crew

if __name__ == "__main__":

    print("=== Customer Support Ticket System ===")
    ticket_input = input("Enter your support issue: ")

    crew.kickoff(
        inputs={
            "ticket": ticket_input
        }
    )

    print("\nTicket processed successfully.")
    print("Check output/support_reply.md for the response.")
