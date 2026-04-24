# business_service.py - This module defines the BusinessService class, which serves as the main orchestrator for our business-in-a-box pipeline. 
# It takes user input (topic and location), validates and normalizes it, and then uses the BusinessCrew to execute a series of tasks that generate market research, a business plan, branding ideas, marketing strategies, and execution steps. 
# The service also includes error handling and logging to ensure that any issues during the pipeline execution are captured and can be debugged effectively. The output is structured in a way that can be easily consumed by the frontend or other parts of the application.
from src.crewFiles.crew import BusinessCrew
from src.core.location import get_location_from_ip
import logging

logger = logging.getLogger(__name__)


class BusinessService:
    def __init__(self):
        self.crew_builder = BusinessCrew()

    def run_business_pipeline(
        self,
        topic: str,
        location: str = None,
        user_ip: str = None
    ):
        """
        Main entry point for generating a business-in-a-box.
        """

        if not topic or not topic.strip():
            raise ValueError("Topic is required")
        topic = topic.strip().lower()
        if "business" not in topic:
            topic += " business"
        if not location:
            location = get_location_from_ip(user_ip)
        if not location or str(location).lower() in ["unknown", "none"]:
            logger.warning("Location could not be resolved, using fallback Nairobi.")
            location = "Nairobi"

       # build the crew (agents + tasks)
        crew = self.crew_builder.crew()

        #Run pipeline
        try:
            result = crew.kickoff(
                inputs={
                    "topic": topic,
                    "location": location
                }
            )

            tasks = result.tasks_output
            # Basic validation to ensure we got outputs for all tasks
            if not tasks or len(tasks) < 5:
                raise ValueError("Crew did not return all required task outputs")

            return {
                "topic": topic,
                "location": location,

                "market_research": self._extract(tasks[0]),
                "business_plan": self._extract(tasks[1]),
                "branding": self._extract(tasks[2]),
                "marketing": self._extract(tasks[3]),
                "execution": self._extract(tasks[4]),
            }

        except Exception as e:
            logger.exception("Crew execution failed")

            return {
                "topic": topic,
                "location": location,
                "error": "Pipeline execution failed",
                "details": str(e),
                "hint": "Check LLM config, task outputs, or CrewAI setup"
            }

    def _extract(self, task_output):
        """
        Converts CrewAI task output into clean JSON-safe dict.
        """

        try:
            # Case 1: Pydantic output 
            if hasattr(task_output, "pydantic") and task_output.pydantic:
                return task_output.pydantic.model_dump()

            # Case 2: JSON output
            if hasattr(task_output, "json") and task_output.json:
                return task_output.json()

            # Case 3: raw string fallback
            if hasattr(task_output, "raw") and task_output.raw:
                return {
                    "text": task_output.raw
                }

            # Final fallback
            return {
                "text": str(task_output)
            }

        except Exception as e:
            logger.exception("Failed to extract task output")
            return {
                "error": str(e),
                "text": str(task_output)
            }