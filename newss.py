import jira
from jira import JIRA

# User credentials (avoid storing password in plain text)
user = "iamok3822@gmail.com"
# Consider using environment variables or secure credential storage for password
import os
apikey = os.environ.get("JIRA_API_TOKEN")  # set via environment variable, never commit
server = "https://shahroz47111.atlassian.net"
jira_server = "https://shahroz47111.atlassian.net"

# Connect to Jira using JIRA library
jira = JIRA(basic_auth=(user,apikey), server=jira_server)

# Issue ID to access
ticket = 'DT-2'

issue = jira.issue(ticket)
print(issue.fields.summary)

