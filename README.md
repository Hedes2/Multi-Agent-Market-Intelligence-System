# Multi Agent Market Intelligence System (Startup Agent)

This project leverages the CrewAI framework to orchestrate a team of specialized AI agents that evaluate and develop a startup idea comprehensively. By breaking down the process of market validation into discrete, highly specialized tasks, this system automates end-to-end research, competitive landscaping, and business strategy formulation.

## Core Concept
The core idea is to simulate an expert startup accelerator team. Given a rough startup concept or topic, the system spins up a sequential pipeline of agents. Each agent focuses on a distinct business domain, passing its findings down to the next step, ensuring that the final business model is deeply rooted in market reality, customer needs, and competitive intelligence.

## System Architecture

The workflow is highly sequential. Each agent relies on the context (the reports) produced by the prior agents in the pipeline.

```mermaid
graph TD
    User([User Input: Startup Topic]) --> M[Market Research Agent]
    
    subgraph Multi-Agent Pipeline
        M -->|Market Report| C[Competitor Research Agent]
        C -->|Competitor Report| Cu[Customer Research Agent]
        Cu -->|Customer Segments Report| P[Product Research Agent]
        P -->|Product Strategy| B[Business Research Agent]
    end
    
    B --> Output([Final Output: Business Research Report])
```

## Agent Roles and Responsibilities

The system is powered by 5 distinct agents:

1. **Market Research Analyst**
   - **Goal:** Analyze market viability, track industry gaps, and evaluate growth trends.
   - **Output:** A detailed markdown report detailing macroeconomic trends and market viability.

2. **Competitor Intelligence Analyst**
   - **Goal:** Identify pre-existing products and conduct deep-dive analysis on competitor strengths and weaknesses.
   - **Output:** A competitive landscaping report highlighting opportunities for differentiation.

3. **Customer Research Specialist**
   - **Goal:** Define target customer segments, outline core needs, and identify unmet pain points.
   - **Output:** A detailed consumer behavior and segmentation report.

4. **Product Strategy Lead**
   - **Goal:** Combine previous insights to define the core product strategy, key features, and unique value proposition.
   - **Output:** A product vision and feature specification report.

5. **Business Model Strategist**
   - **Goal:** Develop a sustainable business model, revenue streams, and monetization strategy.
   - **Output:** The final synthesized business plan and monetization strategy (`Reports/business_research.md`).

## Installation and Setup

Ensure you have Python installed (>=3.10 and <3.14). This project uses `uv` for dependency management.

1. **Install UV:**
   ```bash
   pip install uv
   ```

2. **Install Dependencies:**
   Navigate to the project root and install the required packages:
   ```bash
   uv sync
   ```

3. **Environment Configuration:**
   Create a `.env` file in the root directory and add your API keys:
   ```text
   OPENAI_API_KEY=your-openai-api-key-here
   ```

## Usage

To run the system and kick off the analysis, execute the following command from the root folder:

```bash
crewai run
```

Or you can use python directly:
```bash
python main.py
```

By default, the system will read the topic ("We a startup that wants to create a platform for local artisans to sell their products") from `src/startup_agent/main.py`. You can modify this file to feed a different concept into the pipeline.

The final synthesized business model report will be generated and saved in the local `Reports/` directory.

## Customization

- **Agents:** Modify `src/startup_agent/config/agents.yaml` to change the backstory, role, and goals of each agent.
- **Tasks:** Modify `src/startup_agent/config/tasks.yaml` to alter the expected outputs and explicit instructions.
- **Orchestration:** Modify `src/startup_agent/crew.py` to change the process from `Process.sequential` to `Process.hierarchical` or add custom tools to each agent.
