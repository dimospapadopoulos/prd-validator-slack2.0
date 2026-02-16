# PRD Validator Slack Bot (V2)

Slack bot that validates Product Requirement Documents against quality standards and provides instant feedback.

## Features

- `/validate-prd` command in Slack
- Validates against customizable YAML template
- Scores PRDs 0-100 with pass/fail threshold (90+)
- Shows critical missing sections
- Tracks author for team accountability
- Real-time feedback in Slack channels

## Impact

- Reduces PRD review time from 30 minutes → 30 seconds
- Ensures consistent quality across team
- Catches missing sections before engineering review
- Scalable across X+ product managers

## Tech Stack

- Python 3.11
- Flask (web server)
- slack-bolt (Slack SDK)
- Existing PRD validation engine

## Deployment

Deployed on Render.com with environment variables:
- `SLACK_BOT_TOKEN`
- `SLACK_SIGNING_SECRET`

## Local Development
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables in .env
SLACK_BOT_TOKEN=xoxb-...
SLACK_SIGNING_SECRET=...

# Run server
python app.py
```

## Repository Structure
```
prd-validator-slack/
├── app.py                  # Main Slack bot server
├── validator.py            # PRD validation logic
├── slack_formatter.py      # Slack message formatting
├── templates/
│   └── prd_template.yaml   # Quality standards
├── requirements.txt
└── README.md
```

---

**Author:** Dimos Papadopoulos  
**Version:** 2.0 (Slack integration)  
**Related:** [PRD Validator CLI](https://github.com/dimospapadopoulos/prd-completeness-validator)