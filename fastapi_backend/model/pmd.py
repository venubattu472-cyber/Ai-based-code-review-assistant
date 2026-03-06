class PMDAnalyzer:
    def check_rules(self, code: str) -> list:
        """Implements basic PMD-like rules"""
        issues = []
        
        # Rule 1: NullPointerException check
        if ".length()" in code and "if (" not in code:
            issues.append({
                "rule": "NP_NULL_ON_SOME_PATH",
                "priority": "HIGH",
                "message": "Possible NullPointerException"
            })
            
        # Rule 2: Empty catch block check
        if "try {" in code and "catch {" in code and "//" not in code:
            issues.append({
                "rule": "EMPTY_CATCH_BLOCK",
                "priority": "MEDIUM",
                "message": "Empty catch block detected"
            })
            
        return issues