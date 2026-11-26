"""Retrieve one source-linked Moogili evaluation result."""

import argparse
import asyncio
import json
import os

import httpx2
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

BASE = "https://moogili.com/evaluation/v1"
EXAMPLES = {
    "energy": ("energy_state_profile", "TX"),
    "healthcare": ("facility_intelligence", "455001"),
}


async def retrieve(transport, operation, identifier, evaluation_key):
    headers = {"Authorization": f"Bearer {evaluation_key}"}
    async with httpx2.AsyncClient(headers=headers, timeout=15, trust_env=False) as client:
        if transport == "rest":
            response = await client.post(
                BASE + "/query", json={"operation": operation, "identifier": identifier}
            )
            response.raise_for_status()
            return response.json()

        async with streamable_http_client(BASE + "/mcp", http_client=client) as streams:
            async with ClientSession(*streams) as session:
                await session.initialize()
                result = await session.call_tool(operation, {"identifier": identifier})
                if result.is_error or result.structured_content is None:
                    raise RuntimeError("The MCP call did not return a structured result.")
                return result.structured_content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("transport", choices=("rest", "mcp"))
    parser.add_argument("--example", choices=tuple(EXAMPLES), default="energy")
    args = parser.parse_args()
    key = os.environ.get("MOOGILI_EVALUATION_KEY")
    if not key:
        parser.exit(2, "Set MOOGILI_EVALUATION_KEY in your client environment.\n")
    operation, identifier = EXAMPLES[args.example]
    result = asyncio.run(retrieve(args.transport, operation, identifier, key))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
