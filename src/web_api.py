from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from src.auth import signup as auth_signup, login as auth_login, verify_token as auth_verify_token
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.predictor import GradePredictor


app = Flask(__name__)
# Restrict CORS to development frontend origin (allow credentials for sessions)
CORS(app, resources={r"/*": {"origins": ["http://localhost:5173", "http://localhost:5174"]}}, supports_credentials=True)
predictor = None

# Signup and Login endpoints (must be after app is defined)
@app.route('/signup', methods=['POST'])
def signup_api():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'success': False, 'error': 'Username and password required.'}), 400
    success, message = auth_signup(username, password)
    return jsonify({'success': success, 'message': message}), (200 if success else 400)

@app.route('/login', methods=['POST'])
def login_api():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'success': False, 'error': 'Username and password required.'}), 400
    success, token_or_message = auth_login(username, password)
    if success:
        return jsonify({'success': True, 'token': token_or_message, 'message': 'Login successful.'}), 200
    else:
        return jsonify({'success': False, 'error': token_or_message}), 401

# HTML template for web interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎓 Grade Prediction System</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap" rel="stylesheet">
    <style>
        body {
            font-family: 'Inter', Arial, sans-serif;
            background: linear-gradient(120deg, #f8fafc 0%, #e0e7ef 100%);
            min-height: 100vh;
            margin: 0;
            padding: 0;
        }
        .container {
            background: #fff;
            max-width: 680px;
            margin: 40px auto 40px auto;
            border-radius: 18px;
            box-shadow: 0 6px 34px rgba(0,0,0,0.08);
            padding: 28px;
        }
        .top-row { display:flex; justify-content:space-between; align-items:center; gap:12px; }
        h1 {
            color: #1a365d;
            font-weight: 600;
            margin: 0 0 6px 0;
        }
        .auth-box { display:flex; gap:10px; align-items:center; }
        .auth-forms { display:flex; gap:12px; }
        .small-input { width: 140px; padding:8px 10px; border-radius:8px; border:1px solid #cbd5e1; }
        .link-btn { background:none; border:none; color:#2563eb; cursor:pointer; font-weight:600; }
        h2 { color: #2563eb; font-size: 1.05rem; margin-top: 18px; margin-bottom: 10px; font-weight:600 }
        .cols { display:flex; gap:20px; }
        .col { flex:1; }
        .form-group { margin-bottom:12px }
        label { display:block; margin-bottom:6px; color:#334155; font-weight:500 }
        input, select { width:100%; padding:10px 12px; border-radius:8px; border:1px solid #e2e8f0; background:#f8fafc }
        .auth-result { margin-top:6px; font-size:0.95rem }
        button.primary { background: linear-gradient(90deg,#2563eb 60%,#38bdf8 100%); color:#fff; padding:10px 14px; border-radius:8px; border:none; font-weight:600; cursor:pointer }
        .result { background:#f0f8ff; padding:14px; border-radius:8px; margin-top:12px }
        .error { background:#ffe6e6; color:#d00 }
        @media (max-width: 900px) { .cols { flex-direction:column } .small-input { width:100% } }
    </style>
</head>
<body>
    <div class="container">
        <div class="top-row">
            <div>
                <h1>🎓 Grade Prediction System</h1>
                <div style="color:#64748b; font-size:0.95rem">Predict grades and get course recommendations</div>
            </div>
            <div class="auth-box">
                <div id="authStatus" style="color:#334155; font-weight:600">Not signed in</div>
                <div class="auth-forms">
                    <input id="authUsername" class="small-input" placeholder="username">
                    <input id="authPassword" class="small-input" placeholder="password" type="password">
                    <button id="loginBtn" class="primary" onclick="loginUser()">Login</button>
                    <button id="signupBtn" class="primary" style="background:#10b981" onclick="signupUser()">Sign up</button>
                    <button id="logoutBtn" class="primary" style="background:#ef4444; display:none" onclick="logoutUser()">Logout</button>
                </div>
            </div>
        </div>

        <div style="height:12px"></div>

        <div class="cols">
            <div class="col">
                <form id="predictionForm">
                    <h2>Student Information</h2>
                    <div class="form-group">
                        <label>CGPA (5.0-10.0):</label>
                        <input type="number" name="cgpa" min="5" max="10" step="0.1" required value="8.5">
                    </div>
                    <div class="form-group">
                        <label>Attendance %:</label>
                        <input type="number" name="attendance" min="0" max="100" required value="85">
                    </div>
                    <div class="form-group">
                        <label>Previous Semester Average:</label>
                        <input type="number" name="previous_avg" min="5" max="10" step="0.1" required value="8.2">
                    </div>
                    <div class="form-group">
                        <label>Branch:</label>
                        <select name="branch_code" required>
                            <option value="CSE">CSE</option>
                            <option value="ECE">ECE</option>
                            <option value="ME">ME</option>
                            <option value="CE">CE</option>
                            <option value="EE">EE</option>
                        </select>
                    </div>
                </form>
            </div>
            <div class="col">
                <h2>Course Information</h2>
                <div class="form-group">
                    <label>Difficulty Level (1-5):</label>
                    <input form="predictionForm" type="number" name="difficulty_level" min="1" max="5" required value="3">
                </div>
                <div class="form-group">
                    <label>Credits:</label>
                    <select form="predictionForm" name="credits" required>
                        <option value="2">2</option>
                        <option value="3" selected>3</option>
                        <option value="4">4</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Theory Weight (0.0-1.0):</label>
                    <input form="predictionForm" type="number" name="theory_weight" min="0" max="1" step="0.1" required value="0.6">
                </div>
                <div class="form-group">
                    <label>Course Domain:</label>
                    <select form="predictionForm" name="domain_tags" required>
                        <option value="AI">AI</option>
                        <option value="ML" selected>ML</option>
                        <option value="Web">Web</option>
                        <option value="DBMS">DBMS</option>
                        <option value="Networks">Networks</option>
                        <option value="Security">Security</option>
                        <option value="Data_Science">Data Science</option>
                        <option value="Cloud">Cloud</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Select interests (hold Ctrl to select multiple):</label>
                    <select form="predictionForm" name="interests" multiple size="5" required style="height:120px">
                        <option value="AI">AI</option>
                        <option value="ML" selected>ML</option>
                        <option value="Web">Web</option>
                        <option value="DBMS">DBMS</option>
                        <option value="Networks">Networks</option>
                        <option value="Security">Security</option>
                        <option value="Data_Science">Data Science</option>
                        <option value="Cloud">Cloud</option>
                    </select>
                </div>
                <button class="primary" onclick="submitPrediction(event)">Predict Grade</button>
            </div>
        </div>

        <div id="result"></div>
    </div>
    <script>
        let currentUser = null;

        async function signupUser() {
            const username = document.getElementById('authUsername').value.trim();
            const password = document.getElementById('authPassword').value.trim();
            if (!username || !password) return alert('Enter username and password');
            const res = await fetch('/signup', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({username, password}) });
            const data = await res.json();
            alert(data.message || JSON.stringify(data));
        }

        async function loginUser() {
            const username = document.getElementById('authUsername').value.trim();
            const password = document.getElementById('authPassword').value.trim();
            if (!username || !password) return alert('Enter username and password');
            const res = await fetch('/login', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({username, password}) });
            const data = await res.json();
            if (data.success) {
                    currentUser = username;
                    // store token
                    if (data.token) localStorage.setItem('authToken', data.token);
                    document.getElementById('authStatus').innerText = `Signed in: ${username}`;
                    document.getElementById('logoutBtn').style.display = 'inline-block';
                    document.getElementById('loginBtn').style.display = 'none';
                    document.getElementById('signupBtn').style.display = 'none';
                    alert(data.message || 'Logged in');
            } else {
                alert(data.message || data.error || 'Login failed');
            }
        }

        function logoutUser() {
            currentUser = null;
            localStorage.removeItem('authToken');
            document.getElementById('authStatus').innerText = 'Not signed in';
            document.getElementById('logoutBtn').style.display = 'none';
            document.getElementById('loginBtn').style.display = 'inline-block';
            document.getElementById('signupBtn').style.display = 'inline-block';
            alert('Logged out');
        }

        async function submitPrediction(e) {
            e.preventDefault();
            const form = document.getElementById('predictionForm');
            const formData = new FormData(form);
            const interests = Array.from(formData.getAll('interests'));
            const data = {
                student: {
                    cgpa: parseFloat(formData.get('cgpa')),
                    attendance: parseFloat(formData.get('attendance')),
                    previous_avg: parseFloat(formData.get('previous_avg')),
                    branch_code: formData.get('branch_code')
                },
                course: {
                    difficulty_level: parseInt(formData.get('difficulty_level')),
                    credits: parseInt(formData.get('credits')),
                    theory_weight: parseFloat(formData.get('theory_weight')),
                    domain_tags: formData.get('domain_tags')
                },
                interests: interests
            };
            try {
                const headers = {'Content-Type':'application/json'};
                const token = localStorage.getItem('authToken');
                if (token) headers['Authorization'] = `Bearer ${token}`;
                const res = await fetch('/predict', { method:'POST', headers: headers, body: JSON.stringify(data) });
                const result = await res.json();
                const resultDiv = document.getElementById('result');
                if (result.success) {
                    resultDiv.innerHTML = `<div class="result"><h3>🎯 Prediction Result</h3><p><strong>Predicted Grade:</strong> ${result.predicted_grade}/10.0</p><p><strong>Message:</strong> ${result.message}</p></div>`;
                } else {
                    resultDiv.innerHTML = `<div class="result error"><h3>❌ Error</h3><p>${result.error || result.message}</p></div>`;
                }
            } catch (err) {
                document.getElementById('result').innerHTML = `<div class="result error"><h3>❌ Error</h3><p>Connection error</p></div>`;
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict_grade_api():
    """API endpoint for grade prediction"""
    try:
        data = request.json
        
        student_data = data['student']
        course_data = data['course']
        interests_data = data['interests']
        
        predicted_grade = predictor.predict_grade(student_data, course_data, interests_data)
        
        # Performance interpretation
        if predicted_grade >= 9.0:
            message = "Excellent performance expected! 🎉"
        elif predicted_grade >= 8.0:
            message = "Very good performance expected! ✅"
        elif predicted_grade >= 7.0:
            message = "Good performance expected 📈"
        elif predicted_grade >= 6.0:
            message = "Average performance - consistent effort needed ⚠️"
        else:
            message = "Needs improvement - consider additional support 🚨"
        
        return jsonify({
            'success': True,
            'predicted_grade': predicted_grade,
            'message': message
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'model_loaded': predictor is not None,
        'model_type': predictor.metadata['model_type'] if predictor else 'None'
    })

@app.route('/recommend', methods=['POST'])
def recommend_courses_api():
    """API endpoint for course recommendations by roll number"""
    try:
        from src.course_recommender import CourseRecommender

        # Authorization: Bearer <token>
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return jsonify({'success': False, 'error': 'Authorization token required'}), 401
        token = auth_header.split()[-1]
        ok, sub_or_err = auth_verify_token(token)
        if not ok:
            return jsonify({'success': False, 'error': 'Invalid token: ' + str(sub_or_err)}), 401

        data = request.json
        roll_no = data.get('roll_no')
        top_n = data.get('top_n', 5)
        
        if not roll_no:
            return jsonify({
                'success': False,
                'error': 'Roll number is required'
            }), 400
        
        # Initialize recommender
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        recommender = CourseRecommender(models_dir=os.path.join(project_root, "ML"))
        
        # Get recommendations
        result = recommender.recommend_courses(roll_no, top_n)
        
        if "error" in result:
            return jsonify({
                'success': False,
                'error': result['error']
            }), 400
        
        return jsonify({
            'success': True,
            'student': result['student'],
            'analysis': result['analysis'],
            'trend': result['trend'],
            'recommendations': result['recommendations']
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def start_api(host='0.0.0.0', port=5000):
    """Start the Flask API server"""
    global predictor
    try:
        # Get the ML directory path relative to the project root
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        models_dir = os.path.join(project_root, "ML")
        predictor = GradePredictor(models_dir=models_dir)
        print(f"✅ Model loaded successfully!")
        print(f"🌐 Starting web server at http://{host}:{port}")
        app.run(host=host, port=port, debug=False)
    except Exception as e:
        print(f"❌ Failed to start API: {e}")

if __name__ == '__main__':
    start_api()