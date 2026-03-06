"""
AI Service for advanced code analysis using machine learning
"""
import json
from typing import Dict, List, Any
from datetime import datetime

class AICodeAnalyzer:
    """
    AI-powered code analyzer using pattern recognition and heuristics
    """
    
    def __init__(self):
        self.common_issues = {
            'python': {
                'unused_vars': r'\b(?!for|if|while|def|class|import|from)\w+\s*=',
                'long_lines': 200,
                'missing_docstrings': ['def ', 'class '],
            },
            'javascript': {
                'var_usage': r'\bvar\s+',
                'missing_semicolons': r'[^;]\n',
                'unused_vars': r'\b(?!function|if|for|while|return)\w+\s*=',
            },
            'java': {
                'missing_javadoc': ['public ', 'private ', 'protected '],
                'unused_imports': r'^import\s+',
                'long_methods': 100,
            }
        }
    
    def analyze_code(self, code: str, language: str) -> Dict[str, Any]:
        """
        Perform comprehensive AI analysis on the code
        """
        analysis = {
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'code_length': len(code),
            'lines': len(code.split('\n')),
            'issues': [],
            'metrics': {},
            'suggestions': [],
            'risk_score': 0.0,
            'summary': ''
        }
        
        try:
            # Code quality metrics
            analysis['metrics'] = self._calculate_metrics(code, language)
            
            # Detect issues
            analysis['issues'] = self._detect_issues(code, language)
            
            # Generate suggestions
            analysis['suggestions'] = self._generate_suggestions(code, language, analysis['issues'])
            
            # Calculate risk score
            analysis['risk_score'] = self._calculate_risk_score(analysis['issues'], analysis['metrics'])
            
            # Generate summary
            analysis['summary'] = self._generate_summary(analysis)
            
        except Exception as e:
            analysis['error'] = str(e)
        
        return analysis
    
    def _calculate_metrics(self, code: str, language: str) -> Dict[str, Any]:
        """Calculate code quality metrics"""
        lines = code.split('\n')
        non_empty_lines = [l for l in lines if l.strip()]
        
        metrics = {
            'total_lines': len(lines),
            'code_lines': len(non_empty_lines),
            'comments': self._count_comments(code, language),
            'comment_ratio': 0.0,
            'complexity': self._estimate_complexity(code),
            'avg_line_length': sum(len(l) for l in lines) / len(lines) if lines else 0,
        }
        
        if metrics['code_lines'] > 0:
            metrics['comment_ratio'] = metrics['comments'] / metrics['code_lines']
        
        return metrics
    
    def _count_comments(self, code: str, language: str) -> int:
        """Count comments in code"""
        count = 0
        if language.lower() in ['python', 'ruby']:
            count = code.count('#')
        elif language.lower() in ['javascript', 'java', 'cpp', 'go', 'csharp']:
            count = code.count('//') + code.count('/*') + code.count('*/')
        return count
    
    def _estimate_complexity(self, code: str) -> float:
        """Estimate cyclomatic complexity"""
        complexity = 1.0
        complexity += code.count('if ')
        complexity += code.count('elif ')
        complexity += code.count('else ')
        complexity += code.count('for ')
        complexity += code.count('while ')
        complexity += code.count('case ')
        complexity += code.count('catch ')
        return max(1.0, min(complexity / 10, 10.0))  # Normalize to 1-10 scale
    
    def _detect_issues(self, code: str, language: str) -> List[Dict[str, Any]]:
        """Detect potential issues in code"""
        issues = []
        lines = code.split('\n')
        
        # General issues
        for i, line in enumerate(lines, 1):
            # Long lines
            if len(line) > 120:
                issues.append({
                    'line': i,
                    'type': 'long_line',
                    'severity': 'low',
                    'message': f'Line {i} is {len(line)} characters long. Consider breaking it up.',
                })
            
            # Trailing whitespace
            if line != line.rstrip():
                issues.append({
                    'line': i,
                    'type': 'trailing_whitespace',
                    'severity': 'info',
                    'message': 'Line has trailing whitespace.',
                })
        
        # Language-specific issues
        if language.lower() == 'python':
            issues.extend(self._detect_python_issues(code, lines))
        elif language.lower() == 'javascript':
            issues.extend(self._detect_javascript_issues(code, lines))
        elif language.lower() == 'java':
            issues.extend(self._detect_java_issues(code, lines))
        
        return issues[:20]  # Limit to 20 issues
    
    def _detect_python_issues(self, code: str, lines: List[str]) -> List[Dict[str, Any]]:
        """Detect Python-specific issues"""
        issues = []
        
        # Check for bare except
        if 'except:' in code:
            issues.append({
                'type': 'bare_except',
                'severity': 'high',
                'message': 'Bare except clause found. Catch specific exceptions instead.',
            })
        
        # Check for missing docstrings
        for i, line in enumerate(lines, 1):
            if line.strip().startswith('def ') and not any(
                '"""' in lines[j] or "'''" in lines[j] 
                for j in range(min(i, len(lines) - 1), min(i + 3, len(lines)))
            ):
                issues.append({
                    'line': i,
                    'type': 'missing_docstring',
                    'severity': 'medium',
                    'message': 'Function missing docstring.',
                })
        
        # Check for unused imports
        if 'import ' in code:
            issues.append({
                'type': 'possible_unused_import',
                'severity': 'low',
                'message': 'Review imports for unused dependencies.',
            })
        
        return issues
    
    def _detect_javascript_issues(self, code: str, lines: List[str]) -> List[Dict[str, Any]]:
        """Detect JavaScript-specific issues"""
        issues = []
        
        # Check for var usage
        if ' var ' in code:
            issues.append({
                'type': 'var_usage',
                'severity': 'medium',
                'message': 'Use const/let instead of var for better scoping.',
            })
        
        # Check for console.log
        if 'console.log' in code:
            issues.append({
                'type': 'console_log',
                'severity': 'info',
                'message': 'Remember to remove console.log statements before production.',
            })
        
        return issues
    
    def _detect_java_issues(self, code: str, lines: List[str]) -> List[Dict[str, Any]]:
        """Detect Java-specific issues"""
        issues = []
        
        # Check for public static void main
        if 'public static void main' in code:
            issues.append({
                'type': 'main_method',
                'severity': 'info',
                'message': 'Ensure main method is properly tested.',
            })
        
        # Check for magic numbers
        if any(char.isdigit() for line in lines for char in line if 'public' in line or 'private' in line):
            issues.append({
                'type': 'potential_magic_number',
                'severity': 'low',
                'message': 'Consider extracting magic numbers to named constants.',
            })
        
        return issues
    
    def _generate_suggestions(self, code: str, language: str, issues: List[Dict[str, Any]]) -> List[str]:
        """Generate improvement suggestions"""
        suggestions = []
        
        # Basic suggestions based on language
        if language.lower() == 'python':
            suggestions.append('✓ Follow PEP 8 style guide for Python code')
            suggestions.append('✓ Add type hints for better code maintainability')
            suggestions.append('✓ Use virtual environments for dependency management')
        
        elif language.lower() == 'javascript':
            suggestions.append('✓ Use ESLint for code quality checking')
            suggestions.append('✓ Consider using TypeScript for type safety')
            suggestions.append('✓ Implement proper error handling with try-catch')
        
        elif language.lower() == 'java':
            suggestions.append('✓ Use meaningful variable and method names')
            suggestions.append('✓ Apply SOLID principles for better design')
            suggestions.append('✓ Add unit tests for code coverage')
        
        # Issue-based suggestions
        if any(issue['type'] == 'long_line' for issue in issues):
            suggestions.append('✓ Break down long lines for better readability')
        
        if any(issue['severity'] == 'high' for issue in issues):
            suggestions.append('⚠️ High severity issues detected - immediate action needed')
        
        # General suggestions
        suggestions.append('✓ Add comprehensive error handling')
        suggestions.append('✓ Write descriptive comments and documentation')
        suggestions.append('✓ Implement logging for debugging')
        
        return suggestions[:10]  # Limit to 10 suggestions
    
    def _calculate_risk_score(self, issues: List[Dict[str, Any]], metrics: Dict[str, Any]) -> float:
        """Calculate overall code risk score (0-10)"""
        risk = 1.0
        
        # Count issues by severity
        high_count = sum(1 for i in issues if i.get('severity') == 'high')
        medium_count = sum(1 for i in issues if i.get('severity') == 'medium')
        low_count = sum(1 for i in issues if i.get('severity') == 'low')
        
        risk += high_count * 2
        risk += medium_count * 1.2
        risk += low_count * 0.3
        
        # Factor in complexity
        risk += metrics.get('complexity', 1.0) * 0.5
        
        # Factor in low comment ratio
        if metrics.get('comment_ratio', 0) < 0.1:
            risk += 0.5
        
        return min(risk, 10.0)
    
    def _generate_summary(self, analysis: Dict[str, Any]) -> str:
        """Generate a text summary of the analysis"""
        issues_count = len(analysis['issues'])
        risk = analysis['risk_score']
        
        if risk < 2:
            risk_level = '✅ Low Risk'
        elif risk < 5:
            risk_level = '⚠️ Medium Risk'
        elif risk < 8:
            risk_level = '🔴 High Risk'
        else:
            risk_level = '🚨 Critical Risk'
        
        summary = f"{risk_level} - {issues_count} issues detected\n"
        summary += f"Complexity: {analysis['metrics'].get('complexity', 0):.1f}/10\n"
        summary += f"Code Lines: {analysis['lines']}\n"
        summary += f"Comment Ratio: {analysis['metrics'].get('comment_ratio', 0):.1%}"
        
        return summary


class AIInsightGenerator:
    """Generate AI insights and recommendations"""
    
    @staticmethod
    def generate_insights(analysis: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive insights from analysis"""
        return {
            'brief': AIInsightGenerator._create_brief(analysis),
            'recommendations': AIInsightGenerator._create_recommendations(analysis),
            'next_steps': AIInsightGenerator._create_next_steps(analysis),
        }
    
    @staticmethod
    def _create_brief(analysis: Dict[str, Any]) -> str:
        """Create brief analysis summary"""
        metrics = analysis['metrics']
        return f"""
        Code Quality Assessment:
        - Total Lines: {analysis['lines']}
        - Complexity Score: {metrics.get('complexity', 0):.1f}/10
        - Comments Found: {metrics.get('comments', 0)}
        - Issues Detected: {len(analysis['issues'])}
        - Risk Level: {analysis['risk_score']:.1f}/10
        """.strip()
    
    @staticmethod
    def _create_recommendations(analysis: Dict[str, Any]) -> List[str]:
        """Create detailed recommendations"""
        recommendations = []
        
        # Based on high severity issues
        high_issues = [i for i in analysis['issues'] if i.get('severity') == 'high']
        if high_issues:
            recommendations.append(f"🔴 Fix {len(high_issues)} high-severity issues immediately")
        
        # Based on complexity
        if analysis['metrics'].get('complexity', 0) > 8:
            recommendations.append("📊 Refactor to reduce code complexity")
        
        # Based on comments
        if analysis['metrics'].get('comment_ratio', 0) < 0.05:
            recommendations.append("📝 Add more inline documentation and comments")
        
        # Based on line length
        long_lines = [i for i in analysis['issues'] if i.get('type') == 'long_line']
        if long_lines:
            recommendations.append(f"📏 Improve readability by breaking {len(long_lines)} long lines")
        
        return recommendations[:5] if recommendations else ["✅ Code looks good! Keep up the quality standards."]
    
    @staticmethod
    def _create_next_steps(analysis: Dict[str, Any]) -> List[str]:
        """Create actionable next steps"""
        return [
            "1. Review and address all high-severity issues first",
            "2. Refactor code sections with high complexity",
            "3. Add unit tests for better coverage",
            "4. Document public APIs and complex functions",
            "5. Run automated linting and formatting tools",
            "6. Request code review from team members",
        ]
