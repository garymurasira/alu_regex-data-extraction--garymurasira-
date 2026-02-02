import sys
import re
import json

# Regex patterns used to find different kinds of data in text

# Basic email pattern (username + domain + TLD)
email_pattern = re.compile(r"[a-zA-Z0-9._%+-]+@(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}")

# Matches http/https URLs, with optional ports and paths
url_pattern = re.compile(r"https?:\/\/(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?::\d+)?(?:[/?#][^\s]*)?")

# Simple hashtag format like #coding or #100DaysOfCode
hashtag_pattern = re.compile(r"#[A-Za-z0-9_]{1,30}(?!\w)")

# US-style currency values (e.g. $10, $1,000, $99.99)
# currency_pattern = re.compile(r"\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?")
currency_pattern = re.compile(r"\$(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d{2})?\b")


def input_cleanup(text: str) -> str:
    # Remove script tags to avoid processing injected scripts
    # This is a basic safety cleanup for raw user input
    return re.sub(
        r"<[^>]+>",
        "",
        text,
        flags=re.IGNORECASE | re.DOTALL
    )

def email_filter(email: str) -> str:
    # Hide most of the email username for privacy
    # Example: johndoe@gmail.com -> j***@gmail.com
    try:
        username, domain = email.split("@")
        return username[0] + "***@" + domain
    except ValueError:
        # Fallback if something weird slips through
        return "***@***"

def emails_input_extraction(text: str):
    # Find all email addresses in the text
    return email_pattern.findall(text)

def urls_input_extraction(text: str):
    # Find all URLs in the text
    return url_pattern.findall(text)

def hashtags_input_extraction(text: str):
    # Find all hashtags in the text
    return hashtag_pattern.findall(text)

def currency_input_extraction(text: str):
    # Find all currency values in the text
    return currency_pattern.findall(text)

def main():
    print("--Regex Data Extraction Tool--")
    print("Paste or type your text below.")
    print("Press Ctrl+D (Linux/Mac) or Ctrl+Z then Enter (Windows) when done.\n")

    # Read everything from standard input
    raw_text = sys.stdin.read()

    print("Input received. Processing...\n")

    # Clean the input before running regex on it
    safe_text = input_cleanup(raw_text)

    # Extract data using regex
    emails_raw = emails_input_extraction(safe_text)
    urls = urls_input_extraction(safe_text)
    hashtags = hashtags_input_extraction(safe_text)
    currency = currency_input_extraction(safe_text)

    # Mask email usernames
    emails = [email_filter(email) for email in emails_raw]

    # Package results as JSON
    output = {
        "emails": emails,
        "urls": urls,
        "hashtags": hashtags,
        "currency": currency,
    }

    print(json.dumps(output, indent=4))

if __name__ == "__main__":
    main()
