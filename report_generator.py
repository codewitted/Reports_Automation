from jinja2 import Environment, FileSystemLoader
import pandas as pd
from datetime import datetime
import os

import sys

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class ReportGenerator:
    def __init__(self, template_dir: str = "templates"):
        # Resolve the template directory path
        resolved_template_dir = resource_path(template_dir)
        self.env = Environment(loader=FileSystemLoader(resolved_template_dir))

    def generate_report(self, tickets: list, output_file: str = "report.html"):
        """
        Generate an HTML report from a list of tickets.
        """
        # Process data
        df = pd.json_normalize(tickets)
        
        # Basic stats
        total_tickets = len(tickets)
        
        # Status breakdown
        if not tickets:
             status_counts = {}
             priority_counts = {}
        else:
             # Extract safely as some fields might be nested or missing
             statuses = [t['fields']['status']['name'] for t in tickets if 'fields' in t and 'status' in t['fields']]
             priorities = [t['fields']['priority']['name'] for t in tickets if 'fields' in t and 'priority' in t['fields']]
             
             status_counts = pd.Series(statuses).value_counts().to_dict()
             priority_counts = pd.Series(priorities).value_counts().to_dict()

        template = self.env.get_template("report_template.html")
        
        html_content = template.render(
            generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            total_tickets=total_tickets,
            status_counts=status_counts,
            priority_counts=priority_counts,
            tickets=tickets
        )

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html_content)
        
        print(f"Report generated successfully: {os.path.abspath(output_file)}")
