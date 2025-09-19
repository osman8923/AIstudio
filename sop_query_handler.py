#!/usr/bin/env python3

"""
sop_query_handler.py

A simple script to load the SOP document (common_database_issue_sop.md)
and allow users to query for specific sections by keywords.

Usage:
    python sop_query_handler.py --query "timeout"
"""

import argparse
import re
from collections import OrderedDict


def parse_sop(file_path):
    """
    Parse the SOP markdown file into a mapping of headings to content.
    """
    sections = OrderedDict()
    current_heading = None
    current_content = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            match = re.match(r'^(#{1,6})\s+(.*)', line)
            if match:
                # Save previous section
                if current_heading is not None:
                    sections[current_heading] = ''.join(current_content).strip()
                current_heading = match.group(2).strip()
                current_content = []
            else:
                if current_heading:
                    current_content.append(line)
        # Save last section
        if current_heading is not None:
            sections[current_heading] = ''.join(current_content).strip()
    return sections


def search_sections(sections, query):
    """
    Perform a case-insensitive search for query in headings and content.
    Returns a dict of matching sections.
    """
    results = {}
    q = query.lower()
    for heading, content in sections.items():
        if q in heading.lower() or q in content.lower():
            results[heading] = content
    return results


def main():
    parser = argparse.ArgumentParser(
        description="SOP Document Query Handler"
    )
    parser.add_argument(
        '--query', '-q', required=True,
        help="Search query to look up in the SOP"
    )
    parser.add_argument(
        '--file', '-f', default='soc_document/common_database_issue_sop.md',
        help="Path to the SOP markdown file"
    )
    args = parser.parse_args()

    try:
        sections = parse_sop(args.file)
    except FileNotFoundError:
        print(f"Error: SOP file not found at {args.file}")
        return

    matches = search_sections(sections, args.query)
    if not matches:
        print(f"No matching sections found for query: '{args.query}'")
    else:
        print(f"Found {len(matches)} matching section(s) for query: '{args.query}'\n")
        for heading, content in matches.items():
            print(f"## {heading}\n")
            print(content)
            print()


if __name__ == '__main__':
    main()
