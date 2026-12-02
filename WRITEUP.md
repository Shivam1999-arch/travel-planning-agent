# Travel Planning Agent - Write-up

## 1. What I Built
A Python agent that plans a 3-day trip for a city. User gives City, Budget and Interests. The agent creates a plan, calls tools, checks its own work, and saves a final itinerary in `itinerary.md`. It needs no API key and runs with only Python standard library.

## 2. Design Decisions
**a) 3 Separate Tools instead of 1 big function:** I made `search_tool`, `calculator_tool`, and `writer_tool` as separate functions. This is how real agents work - the brain decides, the tools do the work. It also makes testing easy - if search fails, calculator still works.

**b) Planning Trace before Execution:** Before calling any tool, the agent prints its 5-step plan. This makes the agent transparent. A reviewer can see *why* it did something, not just the final answer. This was a key requirement.

**c) Free Wikipedia API for Search:** I used Wikipedia REST API instead of OpenAI / Google API because it is free, needs no key, and always returns structured data. For a student project, this removes cost and setup barriers.

**d) Safe Calculator:** I restricted calculator to only `0-9 + - * / . ()` characters before using `eval()`. This prevents code injection while still allowing budget math like `15000 / 3`.

**e) Self-Correction Loop:** On failure, agent does Retry -> Fallback -> Adjust Plan. Example: if search fails, it retries with a different query "Jaipur tourism". If that also fails, it uses fallback text so the user still gets an itinerary. If per-day budget < Rs 3000, it removes costly activities and adds a budget note.

## 3. Control Flow
User Input -> Planning Trace -> Step 1: Search Places -> Step 2: Search Food -> Step 3: Calculate Per-Day Budget -> Step 4: Self-Correction Check -> Step 5: Write Report -> Output `itinerary.md` + log file. See `architecture.png` for diagram.

## 4. Limitations
1.  **Search is limited:** Wikipedia gives general info, not live hotel prices, train timings, or weather. It cannot book anything.
2.  **No real LLM:** The agent follows fixed rules, it does not truly "understand" user intent. If user types a typo like "Jiapur", it will still search for that.
3.  **Budget is simple:** It only divides total budget by 3. It does not split budget into hotel / food / travel separately.
4.  **Single city, fixed 3 days:** It cannot plan 5-day or multi-city trips yet.
5.  **No memory:** Every run is fresh. It does not remember past trips or user preferences.

## 5. What I Would Do Differently With More Time
1.  **Add an LLM:** Use a small open-source LLM for better understanding of interests like "romantic" or "family-friendly" and to generate more natural day-wise plans.
2.  **Add More Tools:** Weather tool, Hotel Price tool, Maps / Distance tool to make the itinerary realistic.
3.  **Better Budgeting:** Split budget into Stay (40%), Food (30%), Travel (20%), Shopping (10%) and warn if any category exceeds.
4.  **Web UI:** Build a simple Streamlit UI instead of terminal input, so non-technical users can use it.
5.  **Testing:** Add unit tests for each tool and save logs automatically in JSON format for easier evaluation.

## 6. Conclusion
This project taught me the core idea of Agentic AI: Plan -> Use Tools -> Check -> Correct -> Deliver. Even without an LLM, a well-structured agent with clear tools and self-correction can solve a real problem reliably.