from core.intent_parser import IntentParser
from core.intent_graph_engine import IntentGraphEngine

class StepSynthesizer:

    @staticmethod
    def synthesize(step_text):
        intent = IntentParser.parse(step_text)
        if not intent:
            return None

        src, action, dest = intent
        IntentGraphEngine().learn_transition(src, action, dest)

        return f'''
@when("{step_text}")
def auto_step(context):
    context.page.login(context.auto_user["username"], context.auto_user["password"])
'''
