import jira
from jira import JIRA

# User credentials (avoid storing password in plain text)
user = "iamok3822@gmail.com"
# Consider using environment variables or secure credential storage for password
apikey = "ATATT3xFfGF0dVVxO7a-XLt5Lww2bNBPKYiD81AuCme9rV7_IUMMzSJlHSbaUdyx0R_iO9bXiyGLpr5FRQWAIvgPvuyPEqUyv-91unl1Y8SC4OmOIqF9SD0QFBSPVwu6vTVWrWJ5ZlxkR0TFxCUqZ4u_nLIk5UiUw4KgUoXT0KFuRyjaNeXF_l0=779C1DFD"
server = "https://shahroz47111.atlassian.net"
jira_server = "https://shahroz47111.atlassian.net"

# Connect to Jira using JIRA library
jira = JIRA(basic_auth=(user,apikey), server=jira_server)

# Issue ID to access
ticket = 'DT-2'

issue = jira.issue(ticket)
print(issue.fields.summary)

