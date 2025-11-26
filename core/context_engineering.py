from __future__ import annotations
from typing import Dict, Any

PLANNER_PROMPT_TEMPLATE = '''
User Input: {user_input}
Attachments: {attachments}
Preferences: {preferences}
Goal: Create Tosca automation artifacts for SAP flows.
Please produce a plan JSON with tasks and expected outputs.
'''

WORKER_PROMPT_TEMPLATE = '''
Task: {task}
Plan context: {plan_context}
Produce artifact according to schema.
'''

EVALUATOR_PROMPT_TEMPLATE = '''
Artifacts: {artifacts}
Run rules and checks. Provide an evaluation report.
'''
