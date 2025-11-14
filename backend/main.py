import asyncio
from autogen_agentchat.messages import TextMessage
from teams.travel_team import travel_team

async def main():
    try:
        # Example user message to start the conversation
        user_message = TextMessage(
            content="Hello team, I need help planning a trip to Paris for 5 days. I'm interested in food and culture.",
            source="user"
        )
        
        # Start the team chat with the user message
        print("Starting travel planning conversation...")
        print(f"User: {user_message.content}\n")
        print("Waiting for agents to respond... (this may take 10-30 seconds)\n")
        
        result = await travel_team.run(task=user_message)
        
        # Print the conversation history
        print("\n=== Travel Planning Complete ===\n")
        for message in result.messages:
            print(f"{message.source}: {message.content}\n")
            
    except Exception as e:
        print(f"\n❌ Error occurred: {type(e).__name__}")
        print(f"Details: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())