from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators


@CrewBase
class StartupAgent():
    agents:list[BaseAgent]
    tasks:list[Task]

    #define paths
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    #====agents====
    @agent
    def Market_Research(self) -> Agent:
        return Agent(
            config=self.agents_config['Market_Research'], # type: ignore[index]
            verbose=True
        )

    @agent
    def Competitor_Research(self) -> Agent:
        return Agent(
            config=self.agents_config['Competitor_Research'], # type: ignore[index]
            verbose=True
        )

    @agent
    def Customer_Research(self) -> Agent:
        return Agent(
            config=self.agents_config['Customer_Research'], # type: ignore[index]
            verbose=True
        )

    @agent
    def Product_Research(self) -> Agent:
        return Agent(
            config=self.agents_config['Product_Research'], # type: ignore[index]
            verbose=True
        )

    @agent
    def Business_Research(self) -> Agent:
        return Agent(
            config=self.agents_config['Business_Research'], # type: ignore[index]
            verbose=True
        )

    #====tasks====
    @task
    def Market_task(self) -> Task:
        return Task(
            config=self.tasks_config['Market_task'], # type: ignore[index]
        )

    @task
    def Competitor_task(self) -> Task:
        return Task(
            config=self.tasks_config['Competitor_task'], # type: ignore[index]
        )

    @task
    def Customer_task(self) -> Task:
        return Task(
            config=self.tasks_config['Customer_task'], # type: ignore[index]
        )

    @task
    def Product_task(self) -> Task:
        return Task(
            config=self.tasks_config['Product_task'], # type: ignore[index]
        )

    @task
    def Business_task(self) -> Task:
        return Task(
            config=self.tasks_config['Business_task'], # type: ignore[index]
            output_file='Reports/business_research.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the StartupAgent crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )