#!/usr/bin/env python3
"""
QR Code Generator
Author: Safal Poudel
Description:
  Simple CLI app that takes a URL and generates a PNG QR code image.

Usage:
  python qr_generator.py --url "https://example.com" --out "qr_code.png"
"""

import argparse
import re
import sys

try:
    import qrcode
    from qrcode.constants import ERROR_CORRECT_M
except ImportError:
    print("Missing dependency. Run: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)


def is_valid_url(url: str) -> bool:
    """
    Basic URL validation to catch obvious mistakes.
    Accepts http/https URLs with a host.
    """
    pattern = re.compile(
        r'^(https?://)'            # http:// or https://
        r'([A-Za-z0-9.-]+\.[A-Za-z]{2,})'  # domain.tld
        r'(:\d+)?'                  # optional :port
        r'(/[^\s]*)?$'              # optional path/query/fragment
    )
    return bool(pattern.match(url))


def make_qr(url: str, outfile: str) -> None:
    """
    Build and save a QR code PNG for the given URL.
    """
    qr = qrcode.QRCode(
        version=None,  # auto-fit to data length
        error_correction=ERROR_CORRECT_M
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(outfile)


def main():
    parser = argparse.ArgumentParser(
        description="Generate a QR code PNG from a URL."
    )
    parser.add_argument(
        "--url",
        required=True,
        help="The URL to encode (e.g., https://example.com)."
    )
    parser.add_argument(
        "--out",
        default="qr_code.png",
        help="Output PNG file name (default: qr_code.png)."
    )

    args = parser.parse_args()

    if not is_valid_url(args.url):
        print("Error: Please provide a valid URL starting with http:// or https://", file=sys.stderr)
        sys.exit(2)

    try:
        make_qr(args.url, args.out)
        print(f"QR code generated: {args.out}")
    except Exception as exc:
        print(f"Unexpected error while generating QR code: {exc}", file=sys.stderr)
        sys.exit(3)


if __name__ == "__main__":
    main()