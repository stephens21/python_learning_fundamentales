
class DiagnosticLogger:
    
    def log(self, message):
        print(f"[LOG] {message}")

class DiagnosticEngine:
    
    def __init__(self):
        self.logger = DiagnosticLogger()

    def run(self):
        self.logger.log(f"Running diagnostics...")

router = DiagnosticEngine()
router.run()