#!/usr/bin/env python3
"""dev-tool-8889 - A basic development utility tool."""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(
        prog="dev-tool-8889",
        description="A basic development utility tool."
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    parser.add_argument(
        "--version",
        action="version",
        version="dev-tool-8889 1.0.0"
    )
    parser.add_argument(
        "command",
        nargs="?",
        help="Command to execute"
    )

    args = parser.parse_args()

    if args.verbose:
        print("Verbose mode enabled")

    if args.command:
        print(f"Executing command: {args.command}")
    else:
        parser.print_help()

    return 0


if __name__ == "__main__":
    sys.exit(main())
