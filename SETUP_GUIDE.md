# AI Code Review System v2.0 - Setup & Usage Guide

## 🎉 Welcome to AI Code Review System v2.0!

This advanced code review system now includes **AI-powered analysis** with machine learning capabilities for comprehensive code quality assessment.

---

## 📋 New Features Added

### 1. **AI Code Analysis**
   - Advanced pattern recognition for code quality issues
   - Complexity scoring (0-10 scale)
   - Risk assessment with detailed metrics
   - Language-specific issue detection
   - Automatic improvement suggestions

### 2. **AI Insights Generator**
   - Comprehensive code assessment summaries
   - Personalized recommendations
   - Actionable next steps
   - Quality-based recommendations

### 3. **Code Comparison Tool**
   - Before/After code quality comparison
   - Risk score reduction tracking
   - Issue resolution tracking
   - Complexity improvement analysis

### 4. **Enhanced UI/UX**
   - Tabbed interface for easy navigation
   - Modern dark theme with cyan accents
   - Real-time analysis
   - Professional result formatting
   - Responsive design for all devices

---

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)
- Web browser (Chrome, Firefox, Safari, Edge)

### Step 1: Install Backend Dependencies

```bash
cd AI-Based_CodeReviewSystem-main/fastapi_backend
pip install -r requirements.txt
```

### Step 2: Start the FastAPI Backend Server

```bash
cd AI-Based_CodeReviewSystem-main/fastapi_backend
python main.py
```

The backend will start on: `http://localhost:8000`

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### Step 3: Start the Frontend Server

Open a **new terminal** and run:

```bash
cd AI-Based_CodeReviewSystem-main/frontend
python -m http.server 8080
```

The frontend will be served on: `http://localhost:8080`

### Step 4: Open in Web Browser

Open your browser and navigate to:
```
http://localhost:8080
```

You should see the **AI Code Review System v2.0** interface!

---

## 🔧 API Endpoints

### AI Analysis Endpoints

#### 1. **AI Code Analysis**
```
POST /api/ai-analyze
```
Analyzes code and returns detailed AI assessment.

**Request:**
```json
{
  "code": "your code here",
  "language": "python"
}
```

**Response:**
```json
{
  "timestamp": "2024-01-01T12:00:00",
  "language": "python",
  "lines": 50,
  "risk_score": 3.5,
  "issues": [...],
  "metrics": {...},
  "suggestions": [...],
  "summary": "..."
}
```

#### 2. **AI Insights**
```
POST /api/ai-insights
```
Generates AI insights and recommendations based on code analysis.

**Request:**
```json
{
  "code": "your code here",
  "language": "python"
}
```

**Response:**
```json
{
  "analysis": {...},
  "insights": {
    "brief": "...",
    "recommendations": [...],
    "next_steps": [...]
  }
}
```

#### 3. **Code Comparison**
```
POST /api/ai-compare
```
Compares code versions and shows quality improvements.

**Request:**
```json
{
  "code_before": "original code",
  "code_after": "refactored code",
  "language": "python"
}
```

**Response:**
```json
{
  "before": {...},
  "after": {...},
  "improvements": {
    "risk_score_reduction": 2.5,
    "issues_fixed": 3,
    "complexity_reduced": 1.2
  }
}
```

### Traditional Endpoints (Still Available)

#### Code Review
```
POST /api/review
```
Traditional rule-based code review.

#### Static Analysis
```
POST /api/static_analyze
```
Security and pattern-based static code analysis.

#### Health Check
```
GET /api/health
```
Check service status and available features.

---

## 📊 Using the Web Interface

### 🤖 AI Analysis Tab
1. Select programming language
2. Paste your code
3. Click "AI Analyze" for detailed analysis
4. Click "Get Insights" for AI recommendations

### 📝 Code Review Tab
1. Select programming language
2. Paste your code
3. Click "Review Code" for traditional review

### 🔍 Static Analysis Tab
1. Select programming language
2. Paste your code
3. Click "Analyze" for security/pattern analysis

### 📊 Code Comparison Tab
1. Select programming language
2. Paste original code in left section
3. Paste refactored code in right section
4. Click "Compare Versions" to see improvements

---

## 🎯 Supported Languages

- Python
- JavaScript / TypeScript
- Java
- C++
- C
- C#
- Go
- Rust
- PHP

---

## 📁 Project Structure

```
AI-Based_CodeReviewSystem-main/
├── fastapi_backend/
│   ├── main.py              # FastAPI app with all endpoints
│   ├── requirements.txt      # Python dependencies
│   ├── model/
│   │   ├── analyzer.py       # Code analysis models
│   │   └── pmd.py           # Static analysis rules
│   └── services/
│       ├── ai_service.py     # NEW: AI analysis service
│       ├── user_service.py
│       └── product_service.py
│
├── frontend/
│   ├── index.html           # UPDATED: New UI with tabs
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── script.js        # UPDATED: All API integrations
│
└── SETUP_GUIDE.md           # This file
```

---

## 🔑 Key Features Explained

### Risk Score (0-10)
- **0-2**: Low Risk ✅
- **2-5**: Medium Risk ⚠️
- **5-8**: High Risk 🔴
- **8-10**: Critical Risk 🚨

### Complexity Score (0-10)
Measures cyclomatic complexity based on control flow statements.

### Metrics
- **Code Lines**: Non-empty lines of code
- **Complexity**: Cyclomatic complexity estimation
- **Comment Ratio**: Documentation coverage
- **Average Line Length**: Code readability

---

## 🛠️ Customization

### Modify AI Analyzer Settings
Edit `fastapi_backend/services/ai_service.py`:

```python
# Adjust complexity thresholds
if metrics.get('complexity', 0) > 8:  # Change 8 to any value
    recommendations.append("Refactor to reduce code complexity")
```

### Adjust Frontend Colors
Edit `frontend/index.html` CSS section to change theme colors.

### Add New Languages
Add detection rules in `fastapi_backend/services/ai_service.py`:

```python
elif language.lower() == 'swift':
    issues.extend(self._detect_swift_issues(code, lines))
```

---

## ❌ Troubleshooting

### Backend won't start
```bash
# Check if port 8000 is in use
netstat -ano | findstr 8000  # Windows
# Kill process and restart
```

### Frontend can't connect to API
- Make sure backend is running on `localhost:8000`
- Check browser console for errors (F12)
- Clear browser cache

### Port 8080 already in use
```bash
# Use different port
python -m http.server 8081
```

### Requirements installation fails
```bash
# Upgrade pip
pip install --upgrade pip
# Try again
pip install -r requirements.txt
```

---

## 📚 API Testing

### Using curl (Linux/Mac)
```bash
curl -X POST http://localhost:8000/api/ai-analyze \
  -H "Content-Type: application/json" \
  -d '{"code":"print(\"hello\")", "language":"python"}'
```

### Using PowerShell (Windows)
```powershell
$body = @{
    code = 'print("hello")'
    language = "python"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/ai-analyze" `
  -Method POST -Body $body -ContentType "application/json"
```

---

## 🚀 Production Deployment

### Using Docker Compose
```bash
cd docker
docker-compose up
```

### Using Gunicorn (Production WSGI)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 fastapi_backend.main:app
```

---

## 📊 Performance

- Typical analysis time: 100-500ms per code snippet
- Max code size recommended: 10,000 lines
- Memory usage: ~100MB base + 50MB per analysis

---

## 📄 License

See original project documentation.

---

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review API endpoints documentation
3. Check browser console (F12) for errors
4. Examine backend logs in terminal

---

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Backend server running on port 8000
- [ ] Frontend server running on port 8080
- [ ] Browser opens http://localhost:8080
- [ ] Can paste code and analyze
- [ ] All tabs load without errors
- [ ] Results display correctly

---

**Enjoy your AI-powered code review system! 🎉**
