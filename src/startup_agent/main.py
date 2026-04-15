#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from startup_agent.crew import StartupAgent

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'We a startup that wants to create a platform for local artisans to sell their products',
        'current_year': str(datetime.now().year)
    }

    try:
        StartupAgent().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


