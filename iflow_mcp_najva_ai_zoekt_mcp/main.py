#!/usr/bin/env python3
"""Main entry point for Zoekt MCP server."""

import logging
import sys

logger = logging.getLogger(__name__)


def print_help():
    print("Usage: python main.py <command> [options]")
    print("\nAvailable commands:")
    print("  stdio      - Start the server with stdio transport (default for MCP clients)")
    print("  http       - Start the server with HTTP and SSE transports")
    print("  help       - Show this help message")


def main():
    """Main entry point for MCP server - starts with stdio transport by default."""
    if len(sys.argv) < 2:
        command = "stdio"
    else:
        command = sys.argv[1]

    match command:
        case "stdio":
            from .server import main as server_main
            server_main(transport="stdio")
        case "http":
            from .server import main as server_main
            server_main(transport="http")
        case "help" | "--help" | "-h":
            print_help()
        case _:
            print(f"Unknown command: {command}")
            print_help()
            sys.exit(1)


if __name__ == "__main__":
    main()