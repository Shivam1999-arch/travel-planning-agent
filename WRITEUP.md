# Travel Planning Agent - Project Writeup

## 1. Goal

The goal of this project was to build an autonomous AI agent that can plan a 3-day trip for any city within a user-defined budget.

The user provides three inputs:
- City
- Budget
- Interests

The agent should return a complete, structured itinerary with places, food, day-wise plan, and budget breakdown.

## 2. Approach & Design

The agent follows a classic Agent Loop: **Plan -> Act with Tools -> Observe -> Self-Correct -> Report**.

### Step-by-Step Flow:
1. **Planning Trace:** Before doing any work, the agent prints its 5-step plan. This makes the agent's thinking transparent and easy to debug.
2. **Tool 1 - Search Tool:** Fetches real city information from Wikipedia REST API.
3. **Tool 2 - Calculator Tool:** Calculates per-day budget using `Budget / 3`.
4. **Tool 3 - Writer Tool:** Saves the final report as `itinerary.md`.
5. **Self-Correction Layer:** If any step fails, the agent does not crash. It retries, uses fallback, or adjusts the plan.

### Why This Design?

- **Wikipedia API:** Chosen because it is free, requires no API key, and returns structured, reliable data.
- **Python Standard Library Only:** Used `urllib` and `json` only. No external packages, so the project runs on any machine with just `python agent.py`.
- **Safe Calculator:** The calculator only allows numbers and `+ - * /`. This prevents code injection from user input.
- **Markdown Output:** The final report is saved as Markdown so it is easy to read on GitHub and VS Code.

## 3. Tools Used

| Tool | Purpose | Implementation |
| --- | --- | --- |
| Search Tool | Get city & food info | Wikipedia REST API via `urllib` |
| Calculator Tool | Per-day budget | Safe `eval` with character validation |
| Writer Tool | Save report | Python file write to `itinerary.md` |

## 4. Failures Observed & How Agent Handled Them

This was the most important part of the project - Robustness & Error Handling.

### Failure 1: No Internet Connection
**What Happened:** When WiFi was turned OFF, the Wikipedia API call failed with a timeout error.
**Agent Response:**