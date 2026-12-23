"""Chat with the Personal Chef agent from the terminal.

    uv run python main.py "eggs, rice, spinach"
    uv run python main.py            # asks for ingredients
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "LangChain" / "Agent 101"))


def main():
    from dotenv import load_dotenv

    load_dotenv()
    missing = [k for k in ("OPENAI_API_KEY", "TAVILY_API_KEY") if not os.getenv(k)]
    if missing:
        print(f"Missing in .env: {', '.join(missing)}. Copy .env.sample to .env and fill them in.")
        return 1

    from personal_chef import agent

    ingredients = " ".join(sys.argv[1:]).strip() or input("What ingredients do you have? ").strip()
    if not ingredients:
        print("Please list some ingredients.")
        return 1

    result = agent.invoke({"messages": [{"role": "user", "content": f"I have: {ingredients}"}]})
    print(result["messages"][-1].content)
    return 0


if __name__ == "__main__":
    sys.exit(main())
