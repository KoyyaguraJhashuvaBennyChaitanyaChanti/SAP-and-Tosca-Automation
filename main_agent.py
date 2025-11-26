from __future__ import annotations
from typing import Dict, Any
from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.memory.session_memory import SessionMemory
from project.core.observability import Logger

class MainAgent:
    def __init__(self):
        self.memory = SessionMemory()
        self.planner = Planner(memory=self.memory)
        self.worker = Worker()
        self.evaluator = Evaluator()
        self.logger = Logger()

    def handle_message(self, user_input: str, attachments: Dict[str, str] | None = None) -> Dict[str, Any]:
        self.logger.info('Handling new message')
        plan = self.planner.create_plan(user_input, attachments)
        self.logger.debug(f'Plan created: {plan}')
        artifacts: Dict[str, Any] = {}
        for task in plan.get('tasks', []):
            ttype = task.get('type')
            if ttype == 'doc_parse' and attachments:
                res = self.worker.perform_task(task, plan, attachments)
                artifacts['doc_extraction'] = res['result']
            elif ttype == 'process_map':
                res = self.worker.perform_task(task, plan, attachments)
                plan['process_map'] = res['result']
                artifacts['process_map'] = res['result']
            elif ttype == 'tosca_generate':
                res = self.worker.perform_task(task, plan, attachments)
                plan['modules_artifact'] = res['result']
                artifacts['modules_artifact'] = res['result']
            elif ttype == 'test_orchestrate':
                res = self.worker.perform_task(task, plan, attachments)
                artifacts['testcases_artifact'] = res['result']
            elif ttype == 'evaluate':
                evaluation = self.evaluator.evaluate(artifacts)
                artifacts['evaluation'] = evaluation
        response = {
            'response': 'Artifacts generated',
            'plan': plan,
            'artifacts': artifacts
        }
        return response

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
