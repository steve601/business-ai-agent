# crew.py - This module defines the BusinessCrew class, which sets up the agents and tasks for our business pipeline using the CrewAI framework. 
# Each agent is configured with a specific role (research, planning, branding, marketing, execution) and is connected to an LLM (OpenRouter in this case) to perform its tasks. The tasks are defined with expected output structures using Pydantic models from our API schemas, ensuring that the data produced by each task is well-structured and validated. 
# The crew method combines all agents and tasks into a cohesive unit that can be executed sequentially to generate a complete business-in-a-box solution.
from crewai import Agent, Crew, Process, Task, LLM
from src.api.schemas import (
    MarketResearchReport,
    BusinessPlan,
    BrandIdentity,
    MarketingStrategy,
    ExecutionPlan
)
from dotenv import load_dotenv
from crewai.project import CrewBase, agent, crew, task
import os

load_dotenv()

openrouter_llm = LLM(
    model="openrouter/openai/gpt-oss-120b:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    extra_headers={
        "HTTP-Referer": "http://localhost:3000", 
        "X-Title": "Business Agent Test"
    }
)
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")) 
python_path = os.path.join(base_dir, ".venv", "Scripts", "python.exe")
server_path = os.path.join(base_dir, "mcp_server", "mcpServer.py")

@CrewBase
class BusinessCrew:
    """BusinessCrew setup"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def research_agent(self):
        mcp_config = {
                "market-research-server": { # This should match your FastMCP name
                "command": python_path,
                "args": [server_path],
                }
            
        }
        return Agent(
            config=self.agents_config["research_agent"],
            llm=openrouter_llm,
            mcp_configs=mcp_config,
            verbose=True
        )

    @agent
    def planning_agent(self):
        return Agent(
            config=self.agents_config["planning_agent"],
            llm=openrouter_llm,
            verbose=True
        )

    @agent
    def branding_agent(self):
        return Agent(
            config=self.agents_config["branding_agent"],
            llm=openrouter_llm,
            verbose=True
        )

    @agent
    def marketing_agent(self):
        return Agent(
            config=self.agents_config["marketing_agent"],
            llm=openrouter_llm,
            verbose=True
        )

    @agent
    def execution_agent(self):
        return Agent(
            config=self.agents_config["execution_agent"],
            llm=openrouter_llm,
            verbose=True
        )

    @task
    def research_task(self):
        return Task(
            config=self.tasks_config["research_task"],
            output_pydantic = MarketResearchReport,
        )

    @task
    def planning_task(self):
        return Task(
            config=self.tasks_config["planning_task"],
            output_pydantic = BusinessPlan,
        )
    @task
    def branding_task(self):
        return Task(
            config=self.tasks_config["branding_task"],
            output_pydantic = BrandIdentity,
        )

    @task
    def marketing_task(self):
        return Task(
            config=self.tasks_config["marketing_task"],
            output_pydantic = MarketingStrategy,
        )

    @task
    def execution_task(self):
        return Task(
            config=self.tasks_config["execution_task"],
            output_pydantic = ExecutionPlan,
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents, 
            tasks=self.tasks,   
            process=Process.sequential,
            verbose=False
        )
