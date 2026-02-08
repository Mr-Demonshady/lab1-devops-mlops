import os
import logging
from dotenv import load_dotenv
from email_utils import send_email_alert


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler("app.log"),
            logging.StreamHandler(),
        ],
    )


def main():
    load_dotenv()
    setup_logging()

    logging.info("Application started")

    try:
        trigger_error = os.getenv("TRIGGER_ERROR", "false").lower() == "true"

        if trigger_error:
            # This is intentional for demo/testing
            raise RuntimeError("Simulated error for email alert demo")

        logging.info("Application finished successfully")

    except Exception as e:
        logging.exception("Application error occurred")

        try:
            send_email_alert(
                subject="Lab1 Error Alert",
                body=f"An error occurred in the application:\n\n{str(e)}",
            )
            logging.info("Email alert sent successfully.")
        except Exception as mail_error:
            logging.error(f"Email sending failed: {mail_error}")


if __name__ == "__main__":
    main()
