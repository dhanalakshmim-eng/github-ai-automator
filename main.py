from github_client import get_open_issues, post_label
from classifier import classify_issue

def run():
    print("Fetching open issues from GitHub...")
    issues = get_open_issues()
    
    if not issues:
        print("No open issues found.")
        return
    
    print(f"Found {len(issues)} issue(s). Classifying...\n")
    
    for issue in issues:
        number = issue["number"]
        title = issue["title"]
        body = issue["body"]
        existing_labels = issue["labels"]
        
        if existing_labels:
            print(f"Issue #{number} already has labels {existing_labels} — skipping")
            continue
        
        print(f"Issue #{number}: {title}")
        
        label = classify_issue(title, body)
        print(f"Predicted label: {label}")
        
        post_label(number, label)
        print(f"Done!\n")

if __name__ == "__main__":
    run()