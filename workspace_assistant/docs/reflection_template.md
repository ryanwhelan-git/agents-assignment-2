# Assignment 2 Reflection

**Name:** [Ryan Whelan]
**Option:** [A - Calendar]
**Date:** [7.2.2026]

---

## Tool Design Decisions

### Tools Implemented
1. **[list_upcoming_events]**: [Scans the user's schedule and retrieves a clean list of upcoming calendar meetings]
2. **[create_event]**: [Automatically schedules and inserts a brand new event onto the calendar given a title, start time, and end time]
3. **[delete_event]**: [Removes an existing appointment from the primary calendar instantly using its unique event ID]

### Why These Tools?
[I chose these tools because they form the fundamental core of daily schedule management. A helpful productivity assistant must be able to view what is coming up, book new commitments seamlessly, and clean up or cancel events when plans change. Additionally, I implemented custom direct REST API tools for GitHub to handle repository and issue management, as these were essential for the assignment's requirements. The tools address the primary user of calendar's needs]

### Description Strategy
[I used clear, actionable docstrings and function names so the LLM could easily match user intent to the correct function. I ensured that arguments—like the ISO format requirements for time—were clearly defined so the agent knows exactly what format the Google API needs, helping it translate natural language requests accurately]

---

## Challenges Encountered

### Challenge 1: [GitHub API Validation Errors]
- **Problem:** [The standard Model Context Protocol (MCP) tool provided for searching GitHub returned 422 Unprocessable Entity errors. Even though my credentials were valid, the tool's query format wasn't compatible with what the GitHub API expected]
- **Solution:** [bypassed the unstable MCP search tool entirely by implementing custom, direct-call Python functions that interact straight with the GitHub REST API endpoints]

### Challenge 2: [Authentication & Environment Formatting]
- **Problem:** [Getting the assistant to successfully "talk" to multiple external services caused initial authorization failures. My OPENAI_API_KEY, GITHUB_PERSONAL_ACCESS_TOKEN, and Google credentials.json required a very specific configuration and folder layout to work.]
- **Solution:** [I carefully isolated and verified the environment configuration, ensuring the .env file was correctly formatted. I also discovered that some GitHub repositories had "Issues" disabled by default, which I had to manually enable to allow the assistant to test its functionality.]

### Challenge 3: [Repository Settings]
- **Problem:** [I initially hit a block where I couldn't create issues; I discovered this was because the repository settings had "Issues" disabled by default]
- **Solution:** [I manually enabled the "Issues" feature in my GitHub repository settings to allow the assistant to successfully test the creation and listing tools.]

### Challenge 4: [Context Management]
- **Problem:** [Loading all tools at once caused the agent to "bloat" its memory, making it less effective and more expensive to run]
- **Solution:** [I recognized that a cleaner toolset results in a much smarter, faster-acting assistant. I included the defer_loading hook in my agent configuration to begin addressing this, even though I did not fully implement the "search-before-you-load" tool discovery pattern.]

---

## Error Handling Approach

[-validate config/auth before doing work
-catch API exceptions instead of letting them bubble up
-return explicit error objects rather than raw exceptions
-preserve readable messages for debugging and agent responses]

---

## Ideas for Improvement

If you had more time, what would you add or change?

1. [Improvement idea] - Fully implement the defer_loading pattern by adding a dedicated search_github_tools function to let the agent lazily discover tools dynamically.
2. [Improvement idea] Add a check_conflicts tool for the Calendar to prevent the agent from double-booking slots
3. [Improvement idea] Implement a tool that updates existing events (modifying times or descriptions) rather than just creating or deleting them

---

## Key Learnings

What did you learn from this assignment about building AI agents?

[Building this assignment taught me a lot about how AI agents handle "memory bloating." I learned that loading too many tools into an agent's context window at the same time can overwhelm its instructions and degrade performance. This highlighted why context-management strategies like defer_loading are essential for scaling an agent's capabilities, even if I only laid the groundwork for it in this project.

I also learned that debugging an AI agent requires systematically isolating variables. When an agent breaks, the issue is often outside the code itself. Dealing with file placements like credentials.json, improperly loaded .env variables, or even platform-level quirks (like GitHub Issues being disabled by default) showed me that checking the external environment is just as important as checking the Python logic.

Finally, while pre-built integrations like the MCP toolset are incredibly powerful, encountering API validation errors taught me the value of flexibility. I relied on AI assistance to help construct the code, and utilizing custom direct-call Python functions served as a highly effective workaround. It showed me that when standard tools run into environment-specific hurdles, having the ability to build a direct, simplified API handler is a great alternative path forward to keep a project moving]
