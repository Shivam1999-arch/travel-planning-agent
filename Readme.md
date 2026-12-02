# Travel Planning Agent

An autonomous AI agent that plans a 3-day trip for any city within a given budget. 
The agent uses planning, tool calling, and self-correction to generate a complete itinerary, even when tools fail.

Built in Python with zero external dependencies and no API key required.

---

## Features

- **Planning Trace:** Agent shows its step-by-step plan before execution
- **3 Tools:**
    1. Search Tool - Fetches city information from Wikipedia
    2. Calculator Tool - Calculates per-day budget
    3. Writer Tool - Generates final report as `itinerary.md`
- **Self-Correction:**
    - Retry on search failure
    - Fallback data if retry also fails
    - Budget adjustment if budget is low
    - Input validation for invalid budget
- **Robustness:** Agent never crashes. It recovers and completes the task.

---

## Architecture
