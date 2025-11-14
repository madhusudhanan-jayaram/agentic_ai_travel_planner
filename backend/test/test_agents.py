"""
Tests for AI agents.
"""

import sys
from pathlib import Path
import pytest
from unittest.mock import patch, MagicMock

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class TestPlannerAgent:
    """Test cases for planner agent."""
    
    @patch('models.openAIModel.OPEN_API_KEY', 'test-key-planner')
    def test_planner_agent_import(self):
        """Test that planner_agent can be imported."""
        try:
            from agents.planner_agent import planner_agent
            assert planner_agent is not None
        except Exception as e:
            # API key errors are expected in test environment
            assert 'api_key' in str(e).lower() or 'openai' in str(e).lower()
    
    @patch('models.openAIModel.openai_model_client')
    def test_planner_agent_name(self, mock_client):
        """Test planner agent has correct name."""
        from agents.planner_agent import planner_agent
        assert planner_agent.name == "planner_agent"
    
    @patch('models.openAIModel.openai_model_client')
    def test_planner_agent_has_description(self, mock_client):
        """Test planner agent has a description."""
        from agents.planner_agent import planner_agent
        assert planner_agent.description is not None
        assert "plan" in planner_agent.description.lower()
    
    @patch('models.openAIModel.openai_model_client')
    def test_planner_agent_has_system_message(self, mock_client):
        """Test planner agent has a system message."""
        from agents.planner_agent import planner_agent
        assert planner_agent.system_message is not None
        assert len(planner_agent.system_message) > 0


class TestLocalAgent:
    """Test cases for local agent."""
    
    @patch('models.openAIModel.openai_model_client')
    def test_local_agent_import(self, mock_client):
        """Test that local_agent can be imported."""
        from agents.local_agent import local_agent
        assert local_agent is not None
    
    @patch('models.openAIModel.openai_model_client')
    def test_local_agent_name(self, mock_client):
        """Test local agent has correct name."""
        from agents.local_agent import local_agent
        assert local_agent.name == "local_agent"
    
    @patch('models.openAIModel.openai_model_client')
    def test_local_agent_has_description(self, mock_client):
        """Test local agent has a description."""
        from agents.local_agent import local_agent
        assert local_agent.description is not None
        assert "local" in local_agent.description.lower()
    
    @patch('models.openAIModel.openai_model_client')
    def test_local_agent_system_message(self, mock_client):
        """Test local agent has appropriate system message."""
        from agents.local_agent import local_agent
        assert local_agent.system_message is not None
        assert "local" in local_agent.system_message.lower()


class TestTravelSummaryAgent:
    """Test cases for travel summary agent."""
    
    @patch('models.openAIModel.openai_model_client')
    def test_travel_summary_agent_import(self, mock_client):
        """Test that travel_summary_agent can be imported."""
        from agents.travel_summary_agent import travel_summary_agent
        assert travel_summary_agent is not None
    
    @patch('models.openAIModel.openai_model_client')
    def test_travel_summary_agent_name(self, mock_client):
        """Test travel summary agent has correct name."""
        from agents.travel_summary_agent import travel_summary_agent
        assert travel_summary_agent.name == "travel_summary_agent"
    
    @patch('models.openAIModel.openai_model_client')
    def test_travel_summary_agent_description(self, mock_client):
        """Test travel summary agent has a description."""
        from agents.travel_summary_agent import travel_summary_agent
        assert travel_summary_agent.description is not None
        assert "summarize" in travel_summary_agent.description.lower() or "summary" in travel_summary_agent.description.lower()
    
    @patch('models.openAIModel.openai_model_client')
    def test_travel_summary_agent_mentions_terminate(self, mock_client):
        """Test travel summary agent mentions TERMINATE in system message."""
        from agents.travel_summary_agent import travel_summary_agent
        assert "TERMINATE" in travel_summary_agent.system_message


class TestAllAgents:
    """Test cases for all agents together."""
    
    @patch('models.openAIModel.openai_model_client')
    def test_all_agents_are_unique(self, mock_client):
        """Test that all agents have unique names."""
        from agents.planner_agent import planner_agent
        from agents.local_agent import local_agent
        from agents.travel_summary_agent import travel_summary_agent
        
        agent_names = [
            planner_agent.name,
            local_agent.name,
            travel_summary_agent.name
        ]
        
        assert len(agent_names) == len(set(agent_names)), "Agent names must be unique"
    
    @patch('models.openAIModel.openai_model_client')
    def test_all_agents_have_model_client(self, mock_client):
        """Test that all agents have a model client."""
        from agents.planner_agent import planner_agent
        from agents.local_agent import local_agent
        from agents.travel_summary_agent import travel_summary_agent
        
        agents = [planner_agent, local_agent, travel_summary_agent]
        
        for agent in agents:
            assert hasattr(agent, 'model_client') or hasattr(agent, '_model_client')
