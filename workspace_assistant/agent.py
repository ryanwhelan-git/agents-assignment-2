"""
Consolidated agent definition for Workspace Assistant.

Includes:
- Calendar tools (from `tools.calendar_tools`)
- GitHub API helper tools (from `tools.github_tools`)
- MCP GitHub toolset (optional, from `tools.mcp_tools`)

This file registers the requested helpers:
- `list_my_github_repos`
- `list_open_issues`
- `create_github_issue`

"""

import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool
from google.adk.models.lite_llm import LiteLlm

load_dotenv()

from tools.calendar_tools import calendar_tools
from tools.mcp_tools import get_github_mcp_toolset
from tools.github_tools import (
    list_my_github_repos,
    list_open_issues,
    create_github_issue,
    summarize_repo,
)


def create_agent() -> LlmAgent:
    """Create the Workspace Assistant agent with registered tools."""

    instruction = """You are a Google Workspace assistant that helps users manage
their calendar and GitHub repositories. Use the provided tools for API
interactions when appropriate."""

    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY is not set. Add it to your environment or .env file.")

    # Wrap calendar tools
    wrapped_calendar = [FunctionTool(tool) for tool in calendar_tools]

    # Wrap GitHub helper tools
    github_helper_funcs = [list_my_github_repos, list_open_issues, create_github_issue, summarize_repo]
    wrapped_github_helpers = [FunctionTool(func) for func in github_helper_funcs]

    # Initialize MCP GitHub toolset (kept for assignment requirements)
    github_mcp_toolset = get_github_mcp_toolset()

    # Combine all tools
    all_tools = wrapped_calendar + wrapped_github_helpers + [github_mcp_toolset]

    return LlmAgent(
        name="workspace_assistant",
        model=LiteLlm(model="openai/gpt-4o", api_key=openai_api_key),
        instruction=instruction,
        tools=all_tools,
    )


def create_agent_with_tool_search() -> LlmAgent:
    """Create an agent that configures MCP toolset with deferred loading."""
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY is not set. Add it to your environment or .env file.")

    instruction = "You are a helpful assistant with access to calendar and GitHub tools."

    # Wrap calendar + github helper functions
    wrapped_calendar = [FunctionTool(tool) for tool in calendar_tools]
    github_helper_funcs = [list_my_github_repos, list_open_issues, create_github_issue, summarize_repo]
    wrapped_github_helpers = [FunctionTool(func) for func in github_helper_funcs]

    # MCP toolset with deferred loading
    github_mcp_toolset = get_github_mcp_toolset()
    try:
        github_mcp_toolset.defer_loading = True
    except Exception:
        # Some MCP implementations may not support defer_loading; ignore if absent
        pass

    all_tools = wrapped_calendar + wrapped_github_helpers + [github_mcp_toolset]

    return LlmAgent(
        name="workspace_assistant_tool_search",
        model=LiteLlm(model="openai/gpt-4o", api_key=openai_api_key),
        instruction=instruction,
        tools=all_tools,
    )
