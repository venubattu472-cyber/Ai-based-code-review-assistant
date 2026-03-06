import json
from typing import Dict, List, Any
from transformers import pipeline
from .pmd import PMDAnalyzer  # Rule-based analyzer

class JavaCodeAnalyzer:
    def __init__(self):
        """Initialize analyzers with lazy loading"""
        self._model = None
        self._pmd_analyzer = PMDAnalyzer()
        
    @property
    def model(self):
        """Lazy load the ML model"""
        if self._model is None:
            self._model = pipeline(
                "text-classification",
                model="microsoft/codebert-base",
                tokenizer="microsoft/codebert-base",
                device="cpu"  # Change to "cuda" if available
            )
        return self._model

    def analyze_java_code(self, code: str) -> Dict[str, Any]:
        """Combines ML and rule-based analysis with error handling"""
        if not code.strip():
            raise ValueError("Empty code provided")
            
        results = {
            "ml_analysis": None,
            "rule_analysis": None,
            "dataset_matches": None
        }
        
        try:
            # 1. ML-based analysis
            ml_result = self._run_ml_analysis(code)
            results["ml_analysis"] = ml_result
            
            # 2. Rule-based analysis
            results["rule_analysis"] = self._pmd_analyzer.check_rules(code)
            
            # 3. Dataset comparison
            results["dataset_matches"] = self.find_similar_bugs_in_dataset(code)
            
        except Exception as e:
            results["error"] = str(e)
            
        return results

    def _run_ml_analysis(self, code: str) -> Dict[str, Any]:
        """Run ML analysis with proper error handling"""
        truncated_code = code[:512]  # Model max length
        try:
            ml_result = self.model(truncated_code)
            return {
                "is_buggy": ml_result[0]["label"] == "LABEL_1",
                "confidence": float(ml_result[0]["score"]),
                "truncated": len(code) > 512
            }
        except Exception as e:
            return {
                "error": f"ML analysis failed: {str(e)}",
                "is_buggy": None,
                "confidence": None
            }

    def find_similar_bugs_in_dataset(self, code: str) -> List[Dict]:
        """Compare with CodeXGLUE dataset (stub implementation)"""
        # TODO: Implement proper similarity search
        return []

# Singleton instance for better performance
analyzer = JavaCodeAnalyzer()