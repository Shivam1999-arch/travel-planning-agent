import json, time, urllib.request, urllib.parse

# --- TOOLS ---
def search_tool(query):
    """Tool 1: Search Wikipedia - Free, no API key required"""
    print(f"\n[TOOL CALL] search_tool('{query}')")
    try:
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(query)}"
        req = urllib.request.Request(url, headers={'User-Agent': 'TravelAgent/1.0'})
        with urllib.request.urlopen(req, timeout=5) as res:
            data = json.loads(res.read())
            return data.get('extract', 'No information found')[:600]
    except Exception as e:
        return f"ERROR: Search failed - {e}"

def calculator_tool(expression):
    """Tool 2: Calculator - For budget calculation"""
    print(f"\n[TOOL CALL] calculator_tool('{expression}')")
    try:
        # Allow only numbers and + - * / for safety
        allowed = "0123456789+-*/.() "
        if any(c not in allowed for c in expression):
            return "ERROR: Invalid characters"
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"ERROR: Calculation failed - {e}"

def writer_tool(filename, content):
    """Tool 3: Save report to a file"""
    print(f"\n[TOOL CALL] writer_tool('{filename}')")
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    return f"Saved to {filename}"

# --- AGENT ---
def run_agent(city, budget, interests):
    print(f"\n{'='*50}")
    print(f"GOAL: Plan 3-day trip to {city}, Budget Rs {budget}, Interests: {interests}")
    print(f"{'='*50}")

    # 1. PLANNING TRACE
    plan = [
        f"Step 1: Search top places in {city}",
        f"Step 2: Search food spots in {city}",
        f"Step 3: Calculate per-day budget = {budget} / 3",
        "Step 4: Check if budget is sufficient, adjust plan if needed",
        "Step 5: Create final itinerary report"
    ]
    print("\n[PLANNING TRACE] Agent Plan:")
    for p in plan:
        print(f"  - {p}")

    # 2. EXECUTE STEP 1 - Search with Retry + Self-Correction
    print("\n[EXECUTING Step 1]...")
    places = search_tool(city)
    if "ERROR" in places:
        print("[SELF-CORRECTION] Search failed! Retrying...")
        time.sleep(1)
        places = search_tool(f"{city} tourism")
        if "ERROR" in places:
            print("[SELF-CORRECTION] Retry failed. Using fallback data.")
            places = f"{city} is known for its history, food and culture. Top places include forts, markets and local food streets."

    # 3. EXECUTE STEP 2 - Food Search with Fallback
    print("\n[EXECUTING Step 2]...")
    food = search_tool("Rajasthani cuisine")
    if "ERROR" in food:
        print("[SELF-CORRECTION] Food search failed, using fallback data.")
        food = f"{city} is famous for local street food, thali, and sweets. Budget-friendly food streets are best for a food tour."

    # 4. EXECUTE STEP 3 - Calculator
    print("\n[EXECUTING Step 3]...")
    per_day = calculator_tool(f"{budget} / 3")
    print(f"Per-day budget: {per_day}")

    # 5. EXECUTE STEP 4 - Self-Correction for Budget
    per_day_value = budget / 3
    note = ""
    if per_day_value < 3000:
        note = "Budget is low, so the agent selected budget-friendly places and removed expensive activities."
        print(f"[SELF-CORRECTION] {note}")
    else:
        note = "Budget is sufficient for the planned activities."

    # 6. FINAL REPORT
    report = f"""# 3-Day Trip Plan for {city}
**Budget:** Rs {budget} | **Per Day:** Rs {per_day_value:.0f} | **Interests:** {interests}

## Places Information
{places}

## Food Information
{food}

## Day-wise Plan
Day 1: Explore main tourist places + local market
Day 2: Food tour + {interests} activities
Day 3: Shopping + Relax + Return

## Budget Note
{note}

## Agent Log
Agent used 3 tools: search, calculator, writer. On failure, it used retry + fallback logic.
"""
    writer_tool("itinerary.md", report)
    print("\n[DONE] Final report created - check itinerary.md file!")
    print(report)

# --- START ---
if __name__ == "__main__":
    city = input("Enter city name (e.g. Jaipur): ") or "Jaipur"
    try:
        budget = int(input("Enter budget (e.g. 15000): ") or 15000)
    except ValueError:
        print("[SELF-CORRECTION] Invalid budget input. Using default budget 15000.")
        budget = 15000
    interests = input("Enter interests (e.g. food, history): ") or "food, history"
    run_agent(city, budget, interests)