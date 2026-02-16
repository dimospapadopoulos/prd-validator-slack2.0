"""
Test script for slack_formatter.py
Tests the formatting functions with sample data
"""

# Import our formatter
from slack_formatter import format_for_slack, format_error_message

# Create mock ValidationResult objects (mimicking what validator returns)
class MockValidationResult:
    def __init__(self, section_name, required, found, severity):
        self.section_name = section_name
        self.required = required
        self.found = found
        self.severity = severity
        self.keywords_found = []
        self.score = 10 if found else 0


# Test Case 1: Good PRD (high score)
print("=" * 60)
print("TEST 1: Good PRD (Score 95)")
print("=" * 60)

good_results = [
    MockValidationResult("Executive Summary", True, True, "critical"),
    MockValidationResult("Success Metrics", True, True, "critical"),
    MockValidationResult("Assumptions", True, True, "critical"),
    MockValidationResult("Scope & Requirements", True, True, "critical"),
    MockValidationResult("User Journeys", True, True, "high"),
    MockValidationResult("Technical Considerations", True, True, "high"),
    MockValidationResult("Open Questions", True, True, "high"),
    MockValidationResult("Security & Privacy", True, True, "critical"),
    MockValidationResult("Edge Cases", False, True, "medium"),
    MockValidationResult("Dependencies", False, False, "medium"),
]

formatted_good = format_for_slack(
    results=good_results,
    score=95,
    prd_name="Apple Pay Integration",
    prd_author="Dimos Papadopoulos"
)

print("\nFormatted message blocks:")
import json
print(json.dumps(formatted_good, indent=2))

print("\n" + "=" * 60)
print("TEST 2: Poor PRD (Score 45)")
print("=" * 60)

# Test Case 2: Poor PRD (low score)
poor_results = [
    MockValidationResult("Executive Summary", True, True, "critical"),
    MockValidationResult("Success Metrics", True, False, "critical"),
    MockValidationResult("Assumptions", True, False, "critical"),
    MockValidationResult("Scope & Requirements", True, False, "critical"),
    MockValidationResult("User Journeys", True, False, "high"),
    MockValidationResult("Technical Considerations", True, False, "high"),
    MockValidationResult("Open Questions", True, True, "high"),
    MockValidationResult("Security & Privacy", True, False, "critical"),
    MockValidationResult("Edge Cases", False, False, "medium"),
    MockValidationResult("Dependencies", False, False, "medium"),
]

formatted_poor = format_for_slack(
    results=poor_results,
    score=45,
    prd_name="Quick Feature Request",
    prd_author="Unknown PM"
)

print("\nFormatted message blocks:")
print(json.dumps(formatted_poor, indent=2))

print("\n" + "=" * 60)
print("TEST 3: Error Message")
print("=" * 60)

error_msg = format_error_message("Template file not found. Please contact admin.")
print("\nFormatted error:")
print(json.dumps(error_msg, indent=2))

print("\n" + "=" * 60)
print("✅ ALL TESTS COMPLETED")
print("=" * 60)
print("\nIf you see JSON output above with no errors, slack_formatter.py works!")