import requests
import json
from typing import List, Dict, Optional

class JiraClient:
    def __init__(self, domain: str, email: str, api_token: str):
        self.base_url = domain.rstrip('/')
        self.email = email
        self.api_token = api_token
        self.auth = (self.email, self.api_token)
        self.headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }

    def fetch_tickets(self, jql: str, fields: List[str] = None) -> List[Dict]:
        """
        Fetch tickets from Jira using JQL.
        """
        url = f"{self.base_url}/rest/api/3/search"
        
        if not fields:
            fields = ["summary", "status", "priority", "assignee", "created", "updated", "description"]

        params = {
            "jql": jql,
            "fields": fields,
            "maxResults": 100 
        }

        response = requests.get(
            url,
            headers=self.headers,
            params=params,
            auth=self.auth
        )

        response.raise_for_status()
        return response.json().get("issues", [])

    def test_connection(self) -> bool:
        """
        Test the connection to Jira by fetching the current user.
        """
        url = f"{self.base_url}/rest/api/3/myself"
        try:
            response = requests.get(url, headers=self.headers, auth=self.auth)
            response.raise_for_status()
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
