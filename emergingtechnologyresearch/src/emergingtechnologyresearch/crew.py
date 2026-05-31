from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

from pydantic import BaseModel, Field

class Section(BaseModel):
    title: str = Field(description="Title of the section")
    overview: str = Field(description="Overview of the title")
    keyDevelopments: list[str] = Field(description="Key developments in the title")
    impact: str = Field(description="Impact in the world because of the title")

class ResearchReport(BaseModel):
    title:str = Field(description="Title of the report")
    sections:list[Section] = Field(description="List of sections together forming a report")
    conclusion:str = Field(description="Conclusion of the report")

@CrewBase
class Emergingtechnologyresearch():
    """Emergingtechnologyresearch crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], # type: ignore[index]
            verbose=True
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'], # type: ignore[index]
            verbose=True
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'], # type: ignore[index]
            output_file='report.json',
            output_pydantic=ResearchReport
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Emergingtechnologyresearch crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
