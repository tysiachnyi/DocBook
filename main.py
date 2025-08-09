from __future__ import annotations

import argparse
import sys
from typing import Optional

import requests
import html2text


def fetch_html(
    url: str, timeout: float = 20.0, user_agent: Optional[str] = None
) -> str:
    """
    Download the HTML text for a given URL.

    Parameters:
    - url: The page URL to fetch (must include scheme like https://).
    - timeout: Max seconds to wait for the server to respond. Prevents hanging forever.
    - user_agent: Optional User-Agent header to identify your client.

    Returns:
    - The response body as a Unicode string (HTML).

    Raises:
    - requests.exceptions.RequestException for network errors or HTTP errors
      (we call response.raise_for_status()).
    """

    headers = {
        "User-Agent": user_agent or "DocBook/0.1 (learning; +https://example.com)"
    }

    resp = requests.get(url, headers=headers, timeout=timeout)
    resp.raise_for_status()
    return resp.text


def build_parser() -> argparse.ArgumentParser:
    """
    Create and configure the CLI argument parser.

    Returns:
    - An argparse.ArgumentParser ready to parse command-line arguments.
    """
    parser = argparse.ArgumentParser(
        description="DocBook: fetch a URL (Step 2: just download and preview HTML length)."
    )
    parser.add_argument("url", help="Web page URL to fetch (e.g., https://example.com)")

    # Optional arguments (flags). Note: use types to coerce strings to numbers/bools as needed.
    parser.add_argument(
        "--timeout",
        type=float,
        default=20.0,
        help="Request timeout in seconds (default: 20.0)",
    )
    parser.add_argument(
        "--user-agent",
        default=None,
        help="Override the HTTP User-Agent header (default: DocBook/0.1 ...)",
    )
    return parser


def main():
    parser = argparse.ArgumentParser(
        description="DocBook: fetch a URL and save as EPUB."
    )
    parser.add_argument("url", help="Web page URL to convert")
    args = parser.parse_args()
    print(f"URL: {args.url}")
    data = fetch_html(args.url)
    text = html2text.html2text(data)
    print(text)


if __name__ == "__main__":
    main()
