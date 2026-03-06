from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from services.ai_service import AICodeAnalyzer, AIInsightGenerator
import json
import re
import os

app = FastAPI(title="AI Code Review System", version="2.0")

# Allow CORS from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CodeReviewer:
    """Simple code reviewer with rule-based analysis"""
    
    @staticmethod
    def get_language_name(lang_code):
        """Map language codes to names"""
        lang_map = {
            'python': 'Python',
            'java': 'Java',
            'js': 'JavaScript',
            'javascript': 'JavaScript',
            'cpp': 'C++',
            'c': 'C',
            'csharp': 'C#',
            'go': 'Go',
            'rust': 'Rust',
            'php': 'PHP'
        }
        return lang_map.get(lang_code.lower(), lang_code)
    
    @staticmethod
    def review_code(code: str, language: str) -> dict:
        """Provides code review feedback"""
        if not code or not code.strip():
            return {"error": "No code provided"}
        
        language_name = CodeReviewer.get_language_name(language)
        review = []
        issues = []
        
        # Basic code quality checks
        lines = code.split('\n')
        line_count = len([l for l in lines if l.strip()])
        
        # Check for missing comments in long functions
        if line_count > 20:
            review.append("⚠️ Code is relatively long. Consider breaking it into smaller functions.")
        
        # Check for common issues by language
        lower_code = code.lower()
        
        # Python checks
        if language.lower() == 'python':
            if 'import *' in lower_code:
                issues.append({
                    "severity": "HIGH",
                    "issue": "Wildcard imports",
                    "line": "Various",
                    "suggestion": "Use explicit imports instead of 'import *'"
                })
            
            if 'todo' in lower_code or 'fixme' in lower_code:
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "TODO/FIXME comments found",
                    "line": "Various",
                    "suggestion": "Address or remove TODO/FIXME comments before production"
                })
            
            if code.count('\t') > 0:
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "Mixed indentation",
                    "line": "Various",
                    "suggestion": "Use spaces consistently (PEP 8 recommends 4 spaces)"
                })
        
        # Java checks
        if language.lower() == 'java':
            if re.search(r'System\.out\.println', code):
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "Direct stdout usage",
                    "line": "Various",
                    "suggestion": "Use logging framework (Log4j, SLF4j) instead of System.out"
                })
            
            if '.length()' in code and 'null' not in lower_code:
                issues.append({
                    "severity": "HIGH",
                    "issue": "Potential NullPointerException",
                    "line": "Various",
                    "suggestion": "Add null checks before calling methods on objects"
                })
        
        # JavaScript/Python checks
        if language.lower() in ['javascript', 'js', 'python']:
            if 'var ' in code:
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "Using 'var' keyword",
                    "line": "Various",
                    "suggestion": "Use 'let' or 'const' instead of 'var' for better scoping"
                })
            
            if '==' in code and '===' not in code:
                issues.append({
                    "severity": "MEDIUM",
                    "issue": "Type coercion with == operator",
                    "line": "Various",
                    "suggestion": "Use === for strict equality comparison"
                })
        
        # General checks
        if len(code) > 500:
            issues.append({
                "severity": "LOW",
                "issue": "Large code snippet",
                "line": "N/A",
                "suggestion": "Consider breaking this into smaller, more focused functions"
            })
        
        if code.count('\n') < 3:
            review.append("✓ Code is concise and readable.")
        
        # Calculate complexity score
        complexity_score = min(10, 3 + (line_count // 5) + len(issues))
        
        return {
            "language": language_name,
            "summary": f"Code review for {language_name}",
            "overview": f"Analyzed {line_count} lines of code. Found {len(issues)} issue(s).",
            "issues": issues,
            "code_quality_rating": max(1, 10 - complexity_score),
            "time_complexity": "Unable to determine automatically - depends on algorithm",
            "space_complexity": "Unable to determine automatically - depends on algorithm",
            "suggestions": review if review else ["✓ Code looks good based on style checks"],
            "improvements": [
                "Add docstrings/comments for better code documentation",
                "Follow language-specific style guides",
                "Add error handling for edge cases",
                "Include unit tests for critical functionality"
            ]
        }
    
    @staticmethod
    def static_analyze(code: str, language: str) -> dict:
        """Performs static analysis of code"""
        if not code or not code.strip():
            return {"error": "No code provided"}
        
        language_name = CodeReviewer.get_language_name(language)
        issues = []
        
        lower_code = code.lower()
        
        # Security checks
        if 'eval(' in code or 'exec(' in code:
            issues.append({
                "type": "SECURITY",
                "severity": "CRITICAL",
                "message": "use of eval/exec found - major security risk",
                "impact": "Code injection vulnerability"
            })
        
        if 'password' in lower_code and '***' not in code:
            issues.append({
                "type": "SECURITY",
                "severity": "HIGH",
                "message": "Hardcoded password or sensitive data",
                "impact": "Credentials exposure"
            })
        
        if 'SELECT' in code and "'" in code:
            if 'parameterized' not in lower_code and 'prepared' not in lower_code:
                issues.append({
                    "type": "SECURITY",
                    "severity": "CRITICAL",
                    "message": "Potential SQL injection vulnerability",
                    "impact": "Database compromise possible"
                })
        
        # Code smell checks
        if len(code.split(';')) > 50:
            issues.append({
                "type": "CODE_SMELL",
                "severity": "MEDIUM",
                "message": "File is getting too large",
                "impact": "Reduced maintainability and readability"
            })
        
        if code.count('try') > code.count('except') and code.count('try') > code.count('catch'):
            issues.append({
                "type": "CODE_SMELL",
                "severity": "MEDIUM",
                "message": "Exception handling incomplete",
                "impact": "Unhandled exceptions may crash application"
            })
        
        # Anti-pattern checks
        if 'new Thread(' in code:
            issues.append({
                "type": "ANTI_PATTERN",
                "severity": "MEDIUM",
                "message": "Manual thread creation detected",
                "impact": "Use thread pools (ExecutorService) for better resource management"
            })
        
        if 'sleep(' in code:
            issues.append({
                "type": "ANTI_PATTERN",
                "severity": "MEDIUM",
                "message": "Thread.sleep() found - not recommended",
                "impact": "Consider using scheduling or async/await patterns instead"
            })
        
        # Performance checks
        if code.count('for') > 3:
            issues.append({
                "type": "PERFORMANCE",
                "severity": "LOW",
                "message": "Multiple nested loops detected",
                "impact": "Potential O(n²) or worse time complexity - consider optimization"
            })
        
        return {
            "language": language_name,
            "analysis_type": "Static Code Analysis",
            "code_length": len(code),
            "issues_found": len(issues),
            "issues": issues,
            "summary": {
                "critical": len([i for i in issues if i.get("severity") == "CRITICAL"]),
                "high": len([i for i in issues if i.get("severity") == "HIGH"]),
                "medium": len([i for i in issues if i.get("severity") == "MEDIUM"]),
                "low": len([i for i in issues if i.get("severity") == "LOW"])
            },
            "recommendations": [
                "Fix all CRITICAL and HIGH severity issues before deployment",
                "Address CODE_SMELL issues to improve maintainability",
                "Review ANTI_PATTERN detected and refactor accordingly",
                "Profile code for PERFORMANCE issues under production load"
            ]
        }


# Initialize reviewers
reviewer = CodeReviewer()
ai_analyzer = AICodeAnalyzer()
insight_generator = AIInsightGenerator()


@app.post("/api/review")
async def review_code(request: Request):
    """AI Code Review endpoint"""
    try:
        data = await request.json()
        language = data.get("language", "python")
        code = data.get("code", "")
        
        if not code:
            return {"error": "No code provided"}
        
        review = reviewer.review_code(code, language)
        return review
    except Exception as e:
        return {"error": f"Review failed: {str(e)}"}


@app.post("/api/static_analyze")
async def static_analyze(request: Request):
    """Static Code Analysis endpoint"""
    try:
        data = await request.json()
        language = data.get("language", "python")
        code = data.get("code", "")
        
        if not code:
            return {"error": "No code provided"}
        
        analysis = reviewer.static_analyze(code, language)
        return analysis
    except Exception as e:
        return {"error": f"Analysis failed: {str(e)}"}


@app.get("/")
async def root():
    """Health check endpoint"""
    return {"status": "AI Code Review Service is running", "version": "2.0"}


@app.post("/api/ai-analyze")
async def ai_analyze(request: Request):
    """AI-powered code analysis endpoint"""
    try:
        data = await request.json()
        language = data.get("language", "python")
        code = data.get("code", "")
        
        if not code:
            return {"error": "No code provided"}
        
        analysis = ai_analyzer.analyze_code(code, language)
        return analysis
    except Exception as e:
        return {"error": f"AI analysis failed: {str(e)}", "details": str(e)}


@app.post("/api/ai-insights")
async def ai_insights(request: Request):
    """Generate AI insights and recommendations"""
    try:
        data = await request.json()
        language = data.get("language", "python")
        code = data.get("code", "")
        
        if not code:
            return {"error": "No code provided"}
        
        # First analyze the code
        analysis = ai_analyzer.analyze_code(code, language)
        
        # Then generate insights
        if "error" not in analysis:
            insights = insight_generator.generate_insights(analysis)
            return {
                "analysis": analysis,
                "insights": insights
            }
        else:
            return analysis
    except Exception as e:
        return {"error": f"Insight generation failed: {str(e)}", "details": str(e)}


@app.post("/api/ai-compare")
async def ai_compare(request: Request):
    """Compare code quality improvements"""
    try:
        data = await request.json()
        language = data.get("language", "python")
        code_before = data.get("code_before", "")
        code_after = data.get("code_after", "")
        
        if not code_before or not code_after:
            return {"error": "Both code_before and code_after are required"}
        
        analysis_before = ai_analyzer.analyze_code(code_before, language)
        analysis_after = ai_analyzer.analyze_code(code_after, language)
        
        # Calculate improvements
        improvement = {
            "before": {
                "risk_score": analysis_before.get("risk_score", 0),
                "issues_count": len(analysis_before.get("issues", [])),
                "complexity": analysis_before.get("metrics", {}).get("complexity", 0),
            },
            "after": {
                "risk_score": analysis_after.get("risk_score", 0),
                "issues_count": len(analysis_after.get("issues", [])),
                "complexity": analysis_after.get("metrics", {}).get("complexity", 0),
            },
            "improvements": {
                "risk_score_reduction": round(
                    (analysis_before.get("risk_score", 0) - analysis_after.get("risk_score", 0)), 2
                ),
                "issues_fixed": len(analysis_before.get("issues", [])) - len(analysis_after.get("issues", [])),
                "complexity_reduced": round(
                    (analysis_before.get("metrics", {}).get("complexity", 0) - 
                     analysis_after.get("metrics", {}).get("complexity", 0)), 2
                ),
            }
        }
        
        return improvement
    except Exception as e:
        return {"error": f"Comparison failed: {str(e)}", "details": str(e)}


@app.get("/api/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "service": "AI Code Review System",
        "version": "2.0",
        "features": [
            "AI Code Analysis",
            "Static Code Analysis",
            "Code Review",
            "AI Insights Generation",
            "Code Quality Comparison"
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
