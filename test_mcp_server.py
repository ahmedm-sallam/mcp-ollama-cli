#!/usr/bin/env python3
"""Test the MCP server connection and tools."""

import json
import subprocess
import time
import sys

def test_mcp_server():
    """Test MCP server with multiple messages."""

    # Start the server
    process = subprocess.Popen(
        ["uv", "run", "python", "mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )

    print("Testing MCP Server Connection...")
    print("=" * 50)

    try:
        # Test 1: Initialize
        print("\n1. Sending INITIALIZE...")
        init_msg = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "test", "version": "1.0"}
            }
        }

        process.stdin.write(json.dumps(init_msg) + "\n")
        process.stdin.flush()

        response = process.stdout.readline()
        if response:
            data = json.loads(response)
            print(f"   Response: {data.get('result', {}).get('serverInfo', {})}")
        else:
            print("   ERROR: No response!")

        # Test 2: List tools
        print("\n2. Sending LIST TOOLS...")
        list_msg = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }

        process.stdin.write(json.dumps(list_msg) + "\n")
        process.stdin.flush()

        response = process.stdout.readline()
        if response:
            data = json.loads(response)
            tools = data.get('result', {}).get('tools', [])
            print(f"   Found {len(tools)} tools:")
            for tool in tools:
                print(f"     - {tool.get('name')}")
        else:
            print("   ERROR: No response!")

        # Test 3: Call a tool
        print("\n3. Calling list_documents tool...")
        call_msg = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "list_documents",
                "arguments": {}
            }
        }

        process.stdin.write(json.dumps(call_msg) + "\n")
        process.stdin.flush()

        response = process.stdout.readline()
        if response:
            data = json.loads(response)
            result = data.get('result', {}).get('content', [])
            if result:
                print(f"   Documents: {result[0].get('text', 'No text')}")
        else:
            print("   ERROR: No response!")

        print("\n" + "=" * 50)
        print("All tests completed!")

    finally:
        # Terminate the process
        process.terminate()
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            process.kill()

if __name__ == "__main__":
    test_mcp_server()
