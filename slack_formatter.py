"""
Formats PRD validation results for Slack
"""

def format_for_slack(results, score, prd_name="Untitled PRD", prd_author=None):
    """
    Convert validation results into Slack Block Kit format
    
    Args:
        results: List of ValidationResult objects from validator
        score: Overall score (0-100)
        prd_name: Name of the PRD being validated
        prd_author: Name of the person who submitted the PRD
    
    Returns:
        Dictionary with Slack Block Kit formatted message
    """
    
    # Separate results by status
    missing_critical = [r for r in results if not r.found and r.required and r.severity == 'critical']
    missing_high = [r for r in results if not r.found and r.required and r.severity == 'high']
    missing_medium = [r for r in results if not r.found and r.severity == 'medium']
    found = [r for r in results if r.found]
    
    # Determine status emoji and text
    if score >= 90:
        status_emoji = "✅"
        status_text = "READY FOR REVIEW"
    elif score >= 70:
        status_emoji = "⚠️"
        status_text = "NEEDS IMPROVEMENT"
    else:
        status_emoji = "❌"
        status_text = "NOT READY"
    
    # Build Slack blocks (Slack's rich message format)
    blocks = [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": f"📊 PRD Validation: {prd_name}"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*Author:* {prd_author if prd_author else 'Unknown'}\n*Overall Score:* {score}/100 {status_emoji}\n*Status:* {status_text}"
            }
        },
        {
            "type": "divider"
        }
    ]
    
    # Add critical missing sections
    if missing_critical:
        critical_text = "*🔴 CRITICAL MISSING:*\n"
        for r in missing_critical:
            critical_text += f"• {r.section_name}\n"
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": critical_text
            }
        })
    
    # Add high priority missing
    if missing_high:
        high_text = "*🟡 HIGH PRIORITY MISSING:*\n"
        for r in missing_high:
            high_text += f"• {r.section_name}\n"
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": high_text
            }
        })
    
    # Add medium priority missing (optional sections)
    if missing_medium:
        medium_text = "*🟢 OPTIONAL MISSING:*\n"
        for r in missing_medium:
            medium_text += f"• {r.section_name}\n"
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": medium_text
            }
        })
    
    # Add what's found (show first 5, collapse rest)
    if found:
        found_text = f"*✅ FOUND ({len(found)} sections):*\n"
        found_text += ", ".join([r.section_name for r in found[:5]])
        if len(found) > 5:
            found_text += f" _(+{len(found) - 5} more)_"
        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": found_text
            }
        })
    
    # Add helpful tip at the bottom
    blocks.append({
        "type": "divider"
    })
    
    blocks.append({
        "type": "context",
        "elements": [
            {
                "type": "mrkdwn",
                "text": "💡 *Tip:* Focus on critical sections first. Aim for 90+ score before engineering review."
            }
        ]
    })
    
    return {"blocks": blocks}


def format_error_message(error_text):
    """
    Format error message for Slack
    
    Args:
        error_text: The error message to display
    
    Returns:
        Dictionary with Slack-formatted error message
    """
    return {"blocks": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"❌ *Error validating PRD*\n{error_text}"
                }
            }
        ]
    }