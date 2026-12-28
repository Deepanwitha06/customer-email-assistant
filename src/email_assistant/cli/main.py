from email_assistant.data.sample_emails import SAMPLE_EMAILS
from email_assistant.models.schemas import EmailInput
from email_assistant.services.email_service import process_email


def display_samples():
    """Display available sample emails."""

    print("\n========== SAMPLE EMAILS ==========")

    for index, email in enumerate(SAMPLE_EMAILS, start=1):
        print(f"\n{index}. {email['sender_name']}")
        print(f"   Subject: {email['subject']}")
        print(f"   Body: {email['body']}")

    print("===================================")


def get_custom_email():
    """Collect a customer email from the user."""

    print("\nEnter Customer Email Details")

    sender_name = input("Customer Name: ").strip()
    subject = input("Email Subject: ").strip()

    print("Email Body:")
    body = input("> ").strip()

    return EmailInput(
        sender_name=sender_name,
        subject=subject,
        body=body
    )


def get_selected_email():
    """Get an email using sample selection or manual input."""

    while True:
        print("\n1. Select a sample email")
        print("2. Enter a custom email")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            display_samples()

            try:
                selection = int(
                    input("\nSelect sample email number: ")
                )

                if 1 <= selection <= len(SAMPLE_EMAILS):
                    return EmailInput(
                        **SAMPLE_EMAILS[selection - 1]
                    )

                print("Invalid sample number. Try again.")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "2":
            try:
                return get_custom_email()

            except Exception as error:
                print(f"Invalid email details: {error}")

        elif choice == "3":
            return None

        else:
            print("Invalid choice. Please try again.")


def main():
    """Run the interactive customer email assistant."""

    print("\n====================================")
    print("       AI CUSTOMER EMAIL ASSISTANT")
    print("====================================")

    while True:
        try:
            email = get_selected_email()

            if email is None:
                print("\nExiting Email Assistant. Goodbye!")
                break

            print("\nProcessing customer email...")

            result = process_email(email)

            print("\n========== EMAIL ANALYSIS ==========")
            print(result.analysis.model_dump_json(indent=4))

            print("\n========== GENERATED REPLY ==========")
            print(result.reply.model_dump_json(indent=4))

            print("\nEmail processing completed.")

        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
            break

        except Exception as error:
            print(f"\nError processing email: {error}")


if __name__ == "__main__":
    main()
