# ALU Regex Data Extraction

Overview
--------
This repository contains a small, defensive Python tool that extracts structured data from raw text using regular expressions. It was implemented to satisfy the "Data Extraction & Secure Validation" assignment: extract realistic data (emails, URLs, hashtags, currency) while handling malformed or hostile input.

Contents
--------
- `main.py` - the extraction program (source).
- `sample_input.txt` - example input with realistic variations and some malformed entries.
- `sample_output.json` - expected extraction result for the sample input.

Quick start
-----------
Run the tool from the repository root and provide input via stdin. On Windows you can run:

```bash
python main.py < sample_input.txt
```

The program prints JSON to stdout similar to `sample_output.json`.

What it extracts
-----------------
- Emails: common forms and multi-part domains (e.g. `user@company.co.uk`). Extracted emails are masked (username collapsed) before output to avoid leaking sensitive data.
- URLs: `http` and `https` links including subdomains, ports and query strings.
- Hashtags: single-hash tags like `#ExampleTag`. The implementation intentionally treats double-hash sequences (e.g. `##doublehash`) as malformed; see "Security".
- Currency: US-style amounts like `$1,234.56` and `$99.99`.

Security & defensive behavior
---------------------------
- Input cleanup: the tool strips HTML tags (including `<script>` blocks) before extraction to reduce risk from embedded markup.
- Sensitive handling: email usernames are masked (e.g. `j***@example.com`) so outputs avoid exposing complete addresses.
- Malformed input: unusual or unexpected formats (broken URLs, malformed emails, tags with special characters or extra `#`) are ignored by the regexes. If you want to explicitly reject inputs containing malformed tokens, add validation logic that flags and stops processing.
- Recommendation: do not log raw input in production and consider additional sanitization if data will be persisted or displayed in a browser (context-specific escaping and CSP headers).

Regex notes (high level)
-----------------------
- Email: conservative pattern matching a username and domain with at least a two-letter TLD component.
- URL: matches `http`/`https`, domain-like hostnames, optional port, and optional path/query fragment.
- Hashtag: matches a leading single `#` followed by 1–30 alphanumeric/underscore characters; purposely avoids matching when the tag is immediately followed by a word character.
- Currency: matches `$` followed by digits, optional grouping commas, and optional two-decimal cents.

Files to inspect
----------------
- Source: [main.py](main.py)
- Example input: [sample_input.txt](sample_input.txt)
- Example output: [sample_output.json](sample_output.json)
