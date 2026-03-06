// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// Tab switching functionality
function switchTab(tabName) {
  // Hide all tabs
  const tabs = document.querySelectorAll('.tab-content');
  tabs.forEach(tab => tab.classList.remove('active'));

  // Remove active class from all buttons
  const buttons = document.querySelectorAll('.tab-btn');
  buttons.forEach(btn => btn.classList.remove('active'));

  // Show selected tab
  const selectedTab = document.getElementById(tabName);
  if (selectedTab) {
    selectedTab.classList.add('active');
  }

  // Mark button as active
  event.target.classList.add('active');
}

// Format JSON output nicely
function formatOutput(data) {
  if (typeof data === 'object') {
    return JSON.stringify(data, null, 2);
  }
  return String(data);
}

// Display results in a formatted way
function displayResult(elementId, data, isError = false) {
  const resultBox = document.getElementById(elementId);
  if (!resultBox) return;

  if (isError) {
    resultBox.className = 'result-box error-box';
    if (typeof data === 'object') {
      resultBox.textContent = `❌ ${data.error || 'An error occurred'}\n\n${formatOutput(data)}`;
    } else {
      resultBox.textContent = `❌ ${data}`;
    }
  } else {
    resultBox.className = 'result-box success-box';
    resultBox.textContent = formatOutput(data);
  }
}

// Fetch with error handling
async function fetchAPI(endpoint, method = 'GET', data = null) {
  try {
    const options = {
      method,
      headers: {
        'Content-Type': 'application/json',
      },
    };

    if (data) {
      options.body = JSON.stringify(data);
    }

    const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || `HTTP ${response.status}`);
    }

    return result;
  } catch (error) {
    throw error;
  }
}

// ===== AI Analysis Functions =====

async function analyzeWithAI() {
  const code = document.getElementById('ai-code').value;
  const language = document.getElementById('ai-language').value;
  const resultBox = document.getElementById('ai-result');

  if (!code.trim()) {
    displayResult('ai-result', 'Please enter some code to analyze', true);
    return;
  }

  resultBox.textContent = '🤖 Running AI analysis... Please wait ⏳';
  resultBox.className = 'result-box';

  try {
    const result = await fetchAPI('/api/ai-analyze', 'POST', { code, language });
    
    // Format the result nicely
    let output = `🤖 AI Code Analysis Results\n`;
    output += `Language: ${result.language}\n`;
    output += `Lines of Code: ${result.lines}\n`;
    output += `Complexity Score: ${result.metrics?.complexity?.toFixed(2) || 'N/A'}/10\n`;
    output += `Risk Score: ${result.risk_score?.toFixed(2) || 'N/A'}/10\n`;
    output += `Issues Detected: ${result.issues?.length || 0}\n\n`;

    if (result.summary) {
      output += `Summary:\n${result.summary}\n\n`;
    }

    if (result.issues && result.issues.length > 0) {
      output += `Issues Found:\n`;
      result.issues.forEach((issue, idx) => {
        output += `${idx + 1}. [${issue.severity || 'INFO'}] ${issue.message || issue.type}\n`;
        if (issue.line) output += `   Line: ${issue.line}\n`;
      });
      output += '\n';
    }

    if (result.suggestions && result.suggestions.length > 0) {
      output += `Suggestions:\n`;
      result.suggestions.forEach(suggestion => {
        output += `${suggestion}\n`;
      });
    }

    resultBox.textContent = output;
    resultBox.className = 'result-box success-box';
  } catch (error) {
    displayResult('ai-result', error.message || 'Analysis failed', true);
  }
}

async function generateInsights() {
  const code = document.getElementById('ai-code').value;
  const language = document.getElementById('ai-language').value;
  const resultBox = document.getElementById('ai-result');

  if (!code.trim()) {
    displayResult('ai-result', 'Please enter some code to analyze', true);
    return;
  }

  resultBox.textContent = '💡 Generating AI insights... Please wait ⏳';
  resultBox.className = 'result-box';

  try {
    const result = await fetchAPI('/api/ai-insights', 'POST', { code, language });
    
    let output = `💡 AI Insights & Recommendations\n`;
    output += '='.repeat(40) + '\n\n';

    if (result.insights?.brief) {
      output += `Brief Assessment:\n`;
      output += `${result.insights.brief}\n\n`;
    }

    if (result.insights?.recommendations && result.insights.recommendations.length > 0) {
      output += `Key Recommendations:\n`;
      result.insights.recommendations.forEach((rec, idx) => {
        output += `${idx + 1}. ${rec}\n`;
      });
      output += '\n';
    }

    if (result.insights?.next_steps && result.insights.next_steps.length > 0) {
      output += `Action Items:\n`;
      result.insights.next_steps.forEach(step => {
        output += `${step}\n`;
      });
    }

    resultBox.textContent = output;
    resultBox.className = 'result-box success-box';
  } catch (error) {
    displayResult('ai-result', error.message || 'Insight generation failed', true);
  }
}

// ===== Code Review Functions =====

async function submitCodeReview() {
  const code = document.getElementById('review-code').value;
  const language = document.getElementById('review-language').value;
  const resultBox = document.getElementById('review-result');

  if (!code.trim()) {
    displayResult('review-result', 'Please enter some code to review', true);
    return;
  }

  resultBox.textContent = '📝 Reviewing your code... Please wait ⏳';
  resultBox.className = 'result-box';

  try {
    const result = await fetchAPI('/api/review', 'POST', { code, language });
    
    let output = `📝 Code Review Report\n`;
    output += '='.repeat(40) + '\n\n';

    if (result.language) output += `Language: ${result.language}\n`;
    if (result.overview) output += `Overview: ${result.overview}\n`;
    if (result.code_quality_rating) output += `Quality Rating: ${result.code_quality_rating}/10\n\n`;

    if (result.issues && result.issues.length > 0) {
      output += `Issues Found (${result.issues.length}):\n`;
      result.issues.forEach((issue, idx) => {
        output += `\n${idx + 1}. [${issue.severity}] ${issue.issue}\n`;
        if (issue.line) output += `   Line: ${issue.line}\n`;
        if (issue.suggestion) output += `   Suggestion: ${issue.suggestion}\n`;
      });
      output += '\n';
    }

    if (result.suggestions && result.suggestions.length > 0) {
      output += `Style Suggestions:\n`;
      result.suggestions.forEach(suggestion => {
        output += `• ${suggestion}\n`;
      });
      output += '\n';
    }

    if (result.improvements && result.improvements.length > 0) {
      output += `Improvements:\n`;
      result.improvements.forEach(improvement => {
        output += `• ${improvement}\n`;
      });
    }

    resultBox.textContent = output;
    resultBox.className = 'result-box success-box';
  } catch (error) {
    displayResult('review-result', error.message || 'Review failed', true);
  }
}

// ===== Static Analysis Functions =====

async function submitStaticAnalysis() {
  const code = document.getElementById('static-code').value;
  const language = document.getElementById('static-language').value;
  const resultBox = document.getElementById('static-result');

  if (!code.trim()) {
    displayResult('static-result', 'Please enter some code to analyze', true);
    return;
  }

  resultBox.textContent = '🔍 Running static analysis... Please wait ⏳';
  resultBox.className = 'result-box';

  try {
    const result = await fetchAPI('/api/static_analyze', 'POST', { code, language });
    
    let output = `🔍 Static Code Analysis Report\n`;
    output += '='.repeat(40) + '\n\n';

    if (result.language) output += `Language: ${result.language}\n`;
    if (result.code_length) output += `Code Length: ${result.code_length} characters\n`;
    
    if (result.summary) {
      output += `\nIssue Summary:\n`;
      output += `- Critical: ${result.summary.critical || 0}\n`;
      output += `- High: ${result.summary.high || 0}\n`;
      output += `- Medium: ${result.summary.medium || 0}\n`;
      output += `- Low: ${result.summary.low || 0}\n`;
    }

    if (result.issues && result.issues.length > 0) {
      output += `\nDetailed Issues:\n`;
      result.issues.forEach((issue, idx) => {
        output += `\n${idx + 1}. [${issue.type}] ${issue.severity}\n`;
        output += `   ${issue.message}\n`;
        if (issue.impact) output += `   Impact: ${issue.impact}\n`;
      });
    } else {
      output += `\n✓ No issues found!\n`;
    }

    if (result.recommendations && result.recommendations.length > 0) {
      output += `\nRecommendations:\n`;
      result.recommendations.forEach(rec => {
        output += `• ${rec}\n`;
      });
    }

    resultBox.textContent = output;
    resultBox.className = 'result-box success-box';
  } catch (error) {
    displayResult('static-result', error.message || 'Analysis failed', true);
  }
}

// ===== Code Comparison Functions =====

async function compareCode() {
  const codeBefore = document.getElementById('code-before').value;
  const codeAfter = document.getElementById('code-after').value;
  const language = document.getElementById('compare-language').value;
  const resultBox = document.getElementById('compare-result');

  if (!codeBefore.trim() || !codeAfter.trim()) {
    displayResult('compare-result', 'Please enter both original and refactored code', true);
    return;
  }

  resultBox.textContent = '📊 Comparing code versions... Please wait ⏳';
  resultBox.className = 'result-box';

  try {
    const result = await fetchAPI('/api/ai-compare', 'POST', {
      code_before: codeBefore,
      code_after: codeAfter,
      language
    });

    let output = `📊 Code Quality Comparison\n`;
    output += '='.repeat(50) + '\n\n';

    if (result.before && result.after) {
      output += `Before Refactoring:\n`;
      output += `  Risk Score: ${result.before.risk_score?.toFixed(2) || 'N/A'}/10\n`;
      output += `  Issues: ${result.before.issues_count || 0}\n`;
      output += `  Complexity: ${result.before.complexity?.toFixed(2) || 'N/A'}\n\n`;

      output += `After Refactoring:\n`;
      output += `  Risk Score: ${result.after.risk_score?.toFixed(2) || 'N/A'}/10\n`;
      output += `  Issues: ${result.after.issues_count || 0}\n`;
      output += `  Complexity: ${result.after.complexity?.toFixed(2) || 'N/A'}\n\n`;

      if (result.improvements) {
        output += `Improvements:\n`;
        output += `  Risk Reduction: ${result.improvements.risk_score_reduction >= 0 ? '✓ ' : '✗ '}${result.improvements.risk_score_reduction?.toFixed(2) || 0}\n`;
        output += `  Issues Fixed: ${result.improvements.issues_fixed >= 0 ? '✓ ' : ''}${result.improvements.issues_fixed || 0}\n`;
        output += `  Complexity Reduced: ${result.improvements.complexity_reduced >= 0 ? '✓ ' : ''}${result.improvements.complexity_reduced?.toFixed(2) || 0}\n`;
      }
    }

    if (result.error) {
      displayResult('compare-result', result.error, true);
    } else {
      resultBox.textContent = output;
      resultBox.className = 'result-box success-box';
    }
  } catch (error) {
    displayResult('compare-result', error.message || 'Comparison failed', true);
  }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
  console.log('✓ AI Code Review System v2.0 loaded');
  console.log(`API Base URL: ${API_BASE_URL}`);
});
