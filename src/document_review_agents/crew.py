from __future__ import annotations

import os

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

from .tools import (
    CheckRequiredMetadataTool,
    LoadReviewStandardTool,
    RuleBasedLanguageTool,
    ValidateStructureTool,
)


@CrewBase
class DocumentReviewCrew:
    """Document review crew."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def _model_name(self) -> str:
        return os.getenv("OPENAI_MODEL_NAME", "gpt-5.4")

    @agent
    def structure_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config["structure_reviewer"],  # type: ignore[index]
            llm=self._model_name(),
            verbose=True,
            allow_delegation=False,
            reasoning=True,
            tools=[LoadReviewStandardTool(), ValidateStructureTool()],
        )

    @agent
    def completeness_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config["completeness_reviewer"],  # type: ignore[index]
            llm=self._model_name(),
            verbose=True,
            allow_delegation=False,
            reasoning=True,
            tools=[LoadReviewStandardTool(), CheckRequiredMetadataTool()],
        )

    @agent
    def language_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config["language_reviewer"],  # type: ignore[index]
            llm=self._model_name(),
            verbose=True,
            allow_delegation=False,
            reasoning=True,
            tools=[LoadReviewStandardTool(), RuleBasedLanguageTool()],
        )

    @agent
    def report_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["report_writer"],  # type: ignore[index]
            llm=self._model_name(),
            verbose=True,
            allow_delegation=False,
            reasoning=True,
            tools=[LoadReviewStandardTool()],
        )

    @agent
    def supervisor(self) -> Agent:
        return Agent(
            config=self.agents_config["supervisor"],  # type: ignore[index]
            llm=self._model_name(),
            verbose=True,
            allow_delegation=False,
            reasoning=True,
            tools=[LoadReviewStandardTool()],
        )

    @task
    def structure_review_task(self) -> Task:
        return Task(
            config=self.tasks_config["structure_review_task"],  # type: ignore[index]
            agent=self.structure_reviewer(),
        )

    @task
    def completeness_review_task(self) -> Task:
        return Task(
            config=self.tasks_config["completeness_review_task"],  # type: ignore[index]
            agent=self.completeness_reviewer(),
        )

    @task
    def language_review_task(self) -> Task:
        return Task(
            config=self.tasks_config["language_review_task"],  # type: ignore[index]
            agent=self.language_reviewer(),
        )

    @task
    def report_writer_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_writer_task"],  # type: ignore[index]
            agent=self.report_writer(),
        )

    @task
    def supervisor_task(self) -> Task:
        return Task(
            config=self.tasks_config["supervisor_task"],  # type: ignore[index]
            agent=self.supervisor(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )