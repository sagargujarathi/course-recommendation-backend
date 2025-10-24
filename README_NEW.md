# 🎓 Course Recommendation System

An intelligent course recommendation system that predicts student performance and recommends suitable courses based on their academic history from CampX API.

## ✨ Features

- 🎯 **Grade Prediction**: Predict expected grades for any course based on student profile
- 📊 **Performance Analysis**: Analyze student strengths and weaknesses across different domains
- 🎓 **Course Recommendations**: Get personalized course recommendations by roll number
- 🌐 **Web API**: RESTful API for easy integration
- 📈 **Trend Analysis**: Track student performance trends over semesters
- 🔄 **Real-time Data**: Fetches live data from CampX API

## 📦 Installation

1. Install dependencies:

```powershell
pip install -r requirements.txt
```

## 🚀 Usage

### 1. Course Recommendations (Command Line)

Get course recommendations for a student by roll number:

```powershell
python run_recommender.py 22eg105c25
```

### 2. Web API

Start the API server:

```powershell
python run_api.py
```

The server will start at `http://localhost:5000`

#### API Endpoints:

**Course Recommendations by Roll Number:**

```http
POST /recommend
Content-Type: application/json

{
    "roll_no": "22eg105c25",
    "top_n": 5
}
```

Response:

```json
{
  "success": true,
  "student": {
    "name": "GUJARATHI SAGAR",
    "roll_no": "22EG105C25",
    "branch": "CSE",
    "cgpa": 7.9,
    "attendance": 85.0,
    "previous_avg": 6.54
  },
  "analysis": {
    "strengths": ["Web", "Data_Science", "AI"],
    "weaknesses": ["Security", "Networks"],
    "domain_scores": {
      "AI": 8.0,
      "ML": 7.0,
      "Web": 8.5,
      "DBMS": 8.5,
      "Networks": 7.5,
      "Security": 5.0,
      "Data_Science": 8.0,
      "Cloud": 0
    }
  },
  "recommendations": [
    {
      "course_name": "Full Stack Web Development",
      "domain": "Web",
      "predicted_grade": 8.5,
      "grade_letter": "A",
      "difficulty": 3,
      "credits": 4,
      "description": "React, Node.js, databases, and modern web frameworks",
      "match_score": 8.5,
      "confidence": "high"
    }
  ]
}
```

**Manual Grade Prediction:**

```http
POST /predict
Content-Type: application/json

{
    "student": {
        "cgpa": 8.5,
        "attendance": 85,
        "previous_avg": 8.2,
        "branch_code": "CSE"
    },
    "course": {
        "difficulty_level": 3,
        "credits": 3,
        "theory_weight": 0.6,
        "domain_tags": "AI"
    },
    "interests": ["AI", "ML", "Data_Science"]
}
```

**Health Check:**

```http
GET /health
```

### 3. Command Line Interface

Interactive grade prediction:

```powershell
python run_cli.py
```

### 4. Testing

Test the predictor with sample scenarios:

```powershell
python test_model.py
```

## 📁 Project Structure

```
Course_recommendation/
├── ML/                          # Machine learning models
│   ├── improved_feature_model.pkl
│   ├── feature_scaler.pkl
│   ├── selected_features.json
│   └── improved_model_metadata.json
├── src/
│   ├── predictor.py            # Grade prediction logic
│   ├── student_fetcher.py      # Fetch student data from API
│   ├── course_recommender.py   # Course recommendation engine
│   ├── web_api.py              # Flask web API
│   ├── cli_interface.py        # Command-line interface
│   └── test_predictor.py       # Testing module
├── run_recommender.py          # Run course recommender
├── run_api.py                  # Run web API
├── run_cli.py                  # Run CLI interface
├── test_model.py               # Test the model
└── requirements.txt            # Python dependencies
```

## 🔧 How It Works

1. **Data Fetching**: The system fetches student academic data from the CampX API using the roll number
2. **Performance Analysis**: Analyzes semester-wise grades to identify strengths, weaknesses, and trends
3. **Domain Mapping**: Maps completed subjects to technology domains (AI, Web, DBMS, etc.)
4. **Grade Prediction**: Uses a machine learning model to predict expected grades for different courses
5. **Course Matching**: Matches courses with student interests and performance patterns
6. **Ranking**: Returns ranked course recommendations based on predicted success

## 🎯 Model Details

- **Algorithm**: Random Forest Regressor
- **Features**: CGPA, attendance, previous average, branch, course difficulty, credits, theory weight, domain tags, and student interests
- **Performance**: R² = ~0.85, RMSE = ~0.5 grade points
- **Training Data**: Historical student performance data

## 📚 Available Course Domains

- **AI** (Artificial Intelligence)
- **ML** (Machine Learning)
- **Data_Science** (Big Data, Analytics)
- **Web** (Web Technologies, Full Stack)
- **DBMS** (Database Management)
- **Networks** (Computer Networks, IoT)
- **Security** (Cybersecurity, Cryptography)
- **Cloud** (Cloud Computing, AWS, Azure)

## 💻 Example Output

```
🔍 Fetching data for roll number: 22eg105c25
✅ Found student: GUJARATHI SAGAR (CSE)
📊 CGPA: 7.90

💪 Strengths: Web, Data_Science, AI
📈 Areas to improve: Security, Networks
📉 Recent performance trend: Declining

🎯 Predicting performance for 10 courses...

🎓 Top 5 Course Recommendations:

================================================================================

1. Full Stack Web Development
   Domain: Web | Difficulty: 3/5 | Credits: 4
   Predicted Grade: 8.50 (A)
   Match Score: 8.5/10
   React, Node.js, databases, and modern web frameworks

2. Big Data Analytics
   Domain: Data_Science | Difficulty: 4/5 | Credits: 3
   Predicted Grade: 8.20 (A)
   Match Score: 8.2/10
   Hadoop, Spark, and large-scale data processing

3. Advanced Database Systems
   Domain: DBMS | Difficulty: 3/5 | Credits: 3
   Predicted Grade: 8.15 (A)
   Match Score: 8.5/10
   NoSQL, distributed databases, and optimization

4. Deep Learning
   Domain: AI | Difficulty: 5/5 | Credits: 4
   Predicted Grade: 7.90 (B+)
   Match Score: 8.0/10
   Neural networks, CNNs, RNNs, and modern deep learning architectures

5. Mobile App Development
   Domain: Web | Difficulty: 2/5 | Credits: 3
   Predicted Grade: 7.85 (B+)
   Match Score: 8.5/10
   React Native, Flutter, and cross-platform development

================================================================================
✅ Recommendation complete!
```

## 🔌 API Integration Example

### Python

```python
import requests

# Get course recommendations
response = requests.post('http://localhost:5000/recommend', json={
    'roll_no': '22eg105c25',
    'top_n': 5
})

result = response.json()
if result['success']:
    print(f"Student: {result['student']['name']}")
    print(f"CGPA: {result['student']['cgpa']}")

    for i, course in enumerate(result['recommendations'], 1):
        print(f"{i}. {course['course_name']} - Predicted: {course['predicted_grade']:.2f}")
```

### JavaScript (Fetch API)

```javascript
fetch("http://localhost:5000/recommend", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ roll_no: "22eg105c25", top_n: 5 }),
})
  .then((response) => response.json())
  .then((data) => {
    console.log(`Student: ${data.student.name}`);
    console.log(`CGPA: ${data.student.cgpa}`);
    data.recommendations.forEach((course, i) => {
      console.log(
        `${i + 1}. ${course.course_name} - ${course.predicted_grade.toFixed(2)}`
      );
    });
  });
```

### cURL

```bash
curl -X POST http://localhost:5000/recommend \
  -H "Content-Type: application/json" \
  -d '{"roll_no": "22eg105c25", "top_n": 5}'
```

## 🛠️ Configuration

The system can be configured by modifying the following:

1. **Available Courses**: Edit `src/course_recommender.py` - `available_courses` list
2. **Domain Mapping**: Edit `src/student_fetcher.py` - `domain_mapping` dictionary
3. **API Headers**: Edit `src/student_fetcher.py` - `headers` in `StudentDataFetcher.__init__`
4. **Model Path**: Models are in the `ML/` directory

## 🐛 Troubleshooting

### Model Not Found Error

```
❌ Error loading models: [Errno 2] No such file or directory: 'ML\improved_feature_model.pkl'
```

**Solution**: Ensure all model files are in the `ML/` directory.

### API Connection Error

```
❌ Error fetching student data: Connection refused
```

**Solution**: Check your internet connection and verify the CampX API is accessible.

### Invalid Roll Number

```
❌ Error: API returned status code 404
```

**Solution**: Verify the roll number format (e.g., "22eg105c25") and ensure it exists in the system.

## 📄 License

MIT License

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues or questions, please open an issue on the repository.
