import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_REPO = os.getenv("GITHUB_REPO")

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

BASE_URL = f"https://api.github.com/repos/{GITHUB_REPO}"


def get_open_issues():
    url = f"{BASE_URL}/issues?state=open"
    response = requests.get(url, headers=HEADERS)
    
    if response.status_code == 200:
        issues = response.json()
        result = []
        for issue in issues:
            result.append({
                "number": issue["number"],
                "title": issue["title"],
                "body": issue["body"] or "No description provided",
                "labels": [l["name"] for l in issue["labels"]]
            })
        return result
    else:
        print(f"Error fetching issues: {response.status_code}")
        return []


def post_label(issue_number, label_name):
    url = f"{BASE_URL}/issues/{issue_number}/labels"
    payload = {"labels": [label_name]}
    response = requests.post(url, headers=HEADERS, json=payload)
    
    if response.status_code == 200:
        print(f"Label '{label_name}' posted to issue #{issue_number}")
        return True
    else:
        print(f"Error posting label: {response.status_code}")
        return False


if __name__ == "__main__":
    print("Fetching open issues...")
    issues = get_open_issues()
    
    if issues:
        for issue in issues:
            print(f"\nIssue #{issue['number']}: {issue['title']}")
            print(f"Body: {issue['body'][:100]}")
    else:
        print("No open issues found.")