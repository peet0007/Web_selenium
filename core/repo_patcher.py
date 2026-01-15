class RepoPatcher:
    @staticmethod
    def patch(step_code):
        with open("steps/auto_steps.py", "a", encoding="utf-8") as f:
            f.write(step_code)