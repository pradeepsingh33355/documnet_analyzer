import requests
from typing import List
from app.schemas.CorrectionRequest import Issue

LANGUAGETOOL_SERVER_URL = "http://localhost:8081/v2/check"


def _init_tool():
    return LANGUAGETOOL_SERVER_URL


def correct_text(text: str, issues: List[Issue]) -> str:
    corrected_text = text

    for issue in issues:
        # Accessing the correct text from issue.context.text
        error_text = issue.context.text
        start_offset = issue.offset
        length = issue.length

        # Prepare data for LanguageTool API
        data = {
            "text": error_text,
            "language": "en-US",
        }

        response = requests.post(LANGUAGETOOL_SERVER_URL, data=data)

        if response.status_code != 200:
            raise Exception(f"LanguageTool API returned an error: {response.text}")

        result = response.json()

        # Get matches from the LanguageTool API response
        matches = result.get("matches", [])

        # Iterate through the matches and apply corrections
        for match in matches:
            correction = match.get("replacements", [])
            if correction:
                # Make sure the correction is a string before concatenating
                corrected_text = (
                    corrected_text[:start_offset]
                    + correction[0][
                        "value"
                    ]  # Use the 'value' from the correction object
                    + corrected_text[start_offset + length :]
                )

    return corrected_text
