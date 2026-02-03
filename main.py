import os
import argparse
from dotenv import load_dotenv
from jira_client import JiraClient
from report_generator import ReportGenerator

# Load environment variables from .env file
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Jira Report Automation")
    parser.add_argument("--test-connection", action="store_true", help="Test connection to Jira API")
    parser.add_argument("--dry-run", action="store_true", help="Generate a report with mock data")
    
    args = parser.parse_args()

    # Credentials
    domain = os.getenv("JIRA_DOMAIN")
    email = os.getenv("JIRA_EMAIL")
    token = os.getenv("JIRA_API_TOKEN")

    if args.dry_run:
        print("Running in DRY RUN mode (Mock Data)...")
        # Mock data for testing report generation
        mock_tickets = [
            {
                "key": "PROJ-101",
                "fields": {
                    "summary": "Fix login page crash",
                    "issuetype": {"name": "Bug"},
                    "status": {"name": "To Do"},
                    "priority": {"name": "High"},
                    "assignee": {"displayName": "Alice Dev"}
                }
            },
            {
                "key": "PROJ-102",
                "fields": {
                    "summary": "Update logo on homepage",
                    "issuetype": {"name": "Task"},
                    "status": {"name": "In Progress"},
                    "priority": {"name": "Medium"},
                    "assignee": {"displayName": "Bob Design"}
                }
            }
        ]
        generator = ReportGenerator()
        generator.generate_report(mock_tickets)
        return

    # Normal execution check
    if not all([domain, email, token]) or "your-domain" in domain or "your-email" in email:
        print("Error: Missing or invalid credentials in .env file.")
        print("Please configure JIRA_DOMAIN, JIRA_EMAIL, and JIRA_API_TOKEN.")
        return

    client = JiraClient(domain, email, token)

    if args.test_connection:
        print("Testing connection...")
        if client.test_connection():
            print("Successfully connected to Jira!")
        else:
            print("Failed to connect to Jira.")
        return

    # Fetch and Report
    print("Fetching tickets...")
    # Default JQL: updated within last 30 days, adjust as needed
    try:
        tickets = client.fetch_tickets("updated >= -30d ORDER BY created DESC")
        print(f"Found {len(tickets)} tickets.")
        
        generator = ReportGenerator()
        generator.generate_report(tickets)
    except Exception as e:
        print(f"An error occurred: {e}")

    input("\nPress Enter to close...")

if __name__ == "__main__":
    main()
