import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from agents.planner_agent import planner_agent
from agents.local_agent import local_agent
from agents.travel_summary_agent import travel_summary_agent
from config.settings import MAX_TURNS, TERMINATION_WORDS


travel_team = RoundRobinGroupChat(
    [planner_agent, local_agent, travel_summary_agent],
    termination_condition=MaxMessageTermination(max_messages=MAX_TURNS)
)