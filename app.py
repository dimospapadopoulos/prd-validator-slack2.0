"""
PRD Validator Slack Bot
Validates PRDs against quality standards via Slack commands

Flow:
1. User types: /validate-prd [PRD text]
2. Slack sends POST request to /slack/events
3. Bot extracts text, author, runs validation
4. Formats results and posts back to Slack channel
"""

import os
from slack_bolt import App
from slack_bolt.adapter.flask import SlackRequestHandler
from flask import Flask, request
from dotenv import load_dotenv
import tempfile

from prd_validator import PRDValidator
from slack_formatter import format_for_slack, format_error_message

# Load environment variables from .env file (SLACK_BOT_TOKEN, SLACK_SIGNING_SECRET)
load_dotenv()

# Initialize Slack app with credentials from .env
slack_app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)

# Initialize Flask web server (receives Slack requests)
flask_app = Flask(__name__)
handler = SlackRequestHandler(slack_app)

# Path to PRD validation template
TEMPLATE_PATH = "templates/prd_template.yaml"


@slack_app.command("/validate-prd")
def handle_validate_command(ack, command, respond, client):
    """
    Handles /validate-prd slash command
    
    Parameters (provided by Slack automatically):
        ack: Function to acknowledge command (must call within 3 seconds)
        command: Dictionary containing command data (text, user_name, channel_id)
        respond: Function to post message back (more reliable than say)
        client: Slack API client for advanced features
    """
    
    # Acknowledge immediately (Slack requires response < 3 seconds or it times out)
    ack()
    
    try:
        # Extract PRD text from command (everything after /validate-prd)
        prd_text = command.get('text', '').strip()
        
        # Extract author from Slack (automatically provided by Slack)
        user_name = command.get('user_name', 'Unknown')
        
        # Validate that user provided PRD text
        if not prd_text:
            respond(format_error_message(
                "Please provide PRD text after the command.\n\n"
                "*Usage:* `/validate-prd [paste your PRD here]`\n\n"
                "*Example:*\n"
                "```/validate-prd\n"
                "# Apple Pay Integration\n"
                "## Executive Summary\n"
                "We need to add Apple Pay...```"
            ))
            return
        
        # Create temporary file for validation (validator expects file path, not text)
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False, encoding='utf-8') as f:
            f.write(prd_text)
            temp_path = f.name
        
        # Run validation using existing validator logic
        validator = PRDValidator(TEMPLATE_PATH)
        results, score = validator.validate_prd(temp_path)
        
        # Clean up temporary file
        os.unlink(temp_path)
        
        # Extract PRD name from first line if it's a markdown heading (e.g., # Apple Pay)
        first_line = prd_text.split('\n')[0].strip()
        if first_line.startswith('#'):
            prd_name = first_line.lstrip('#').strip()
        else:
            prd_name = "Untitled PRD"
        
        # Format results using slack_formatter
        formatted_results = format_for_slack(
            results=results,
            score=score,
            prd_name=prd_name,
            prd_author=user_name
        )
        
        # Send formatted results back to Slack channel (use respond instead of say)
        respond(formatted_results)
        
    except FileNotFoundError:
        # Template file missing (configuration error)
        respond(format_error_message(
            "Configuration error: Template file not found.\n"
            "Please contact the bot administrator."
        ))
    except Exception as e:
        # Catch all other errors and show user-friendly message
        respond(format_error_message(
            f"Unexpected error occurred:\n`{str(e)}`\n\n"
            "Please contact the bot administrator or try again."
        ))

@flask_app.route("/slack/events", methods=["POST"])
def slack_events():
    """
    Main endpoint that receives all Slack events
    Slack will POST to this URL when users run commands
    """
    return handler.handle(request)


@flask_app.route("/health", methods=["GET"])
def health_check():
    """
    Health check endpoint to verify server is running
    Useful for monitoring and deployment systems
    """
    return {"status": "healthy", "service": "prd-validator-slack"}


if __name__ == "__main__":
    # Start Flask server for local development
    # In production, this will be handled by deployment platform (Render/Replit)
    print("=" * 60)
    print("🚀 PRD Validator Bot Starting...")
    print("=" * 60)
    print(f"📋 Template: {TEMPLATE_PATH}")
    print(f"✅ Bot Token: {os.environ.get('SLACK_BOT_TOKEN', 'NOT SET')[:20]}...")
    print(f"✅ Signing Secret: {'SET' if os.environ.get('SLACK_SIGNING_SECRET') else 'NOT SET'}")
    print(f"🌐 Server will run on: http://localhost:3000")
    print("📡 Slack endpoint: http://localhost:3000/slack/events")
    print("=" * 60)
    flask_app.run(host="0.0.0.0", port=3000, debug=True)