
# create json file : langgraph.json
{
  "dependencies": ["."],
  "graphs": {
    "agent": "./personal_chef.py:agent"
  },
  "env": "../../.env"
}

# run command
uv run langgraph dev