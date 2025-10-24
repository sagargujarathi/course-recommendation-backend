import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.student_fetcher import StudentDataFetcher
from src.predictor import GradePredictor

class CourseRecommender:
    """Main course recommendation system"""
    
    def __init__(self, models_dir="ML"):
        """Initialize the recommender with predictor and fetcher"""
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        models_path = os.path.join(project_root, models_dir)
        
        self.predictor = GradePredictor(models_dir=models_path)
        self.fetcher = StudentDataFetcher()
        
        # Available courses with metadata
        self.available_courses = [
            # Existing and new courses
            {"name": "Advanced Machine Learning", "domain_tags": "ML", "difficulty_level": 4, "credits": 4, "theory_weight": 0.7, "description": "Deep dive into ML algorithms, neural networks, and advanced topics"},
            {"name": "Deep Learning", "domain_tags": "AI", "difficulty_level": 5, "credits": 4, "theory_weight": 0.6, "description": "Neural networks, CNNs, RNNs, and modern deep learning architectures"},
            {"name": "Big Data Analytics", "domain_tags": "Data_Science", "difficulty_level": 4, "credits": 3, "theory_weight": 0.5, "description": "Hadoop, Spark, and large-scale data processing"},
            {"name": "Cloud Computing", "domain_tags": "Cloud", "difficulty_level": 3, "credits": 3, "theory_weight": 0.4, "description": "AWS, Azure, cloud architecture and deployment"},
            {"name": "Cyber Security", "domain_tags": "Security", "difficulty_level": 4, "credits": 3, "theory_weight": 0.6, "description": "Network security, cryptography, and ethical hacking"},
            {"name": "Full Stack Web Development", "domain_tags": "Web", "difficulty_level": 3, "credits": 4, "theory_weight": 0.3, "description": "React, Node.js, databases, and modern web frameworks"},
            {"name": "Advanced Database Systems", "domain_tags": "DBMS", "difficulty_level": 3, "credits": 3, "theory_weight": 0.5, "description": "NoSQL, distributed databases, and optimization"},
            {"name": "Computer Networks and IoT", "domain_tags": "Networks", "difficulty_level": 3, "credits": 3, "theory_weight": 0.6, "description": "Advanced networking, IoT protocols, and edge computing"},
            {"name": "Natural Language Processing", "domain_tags": "AI", "difficulty_level": 5, "credits": 4, "theory_weight": 0.7, "description": "Text processing, transformers, and language models"},
            {"name": "Mobile App Development", "domain_tags": "Web", "difficulty_level": 2, "credits": 3, "theory_weight": 0.3, "description": "React Native, Flutter, and cross-platform development"},
            # New diverse courses
            {"name": "Blockchain Technologies", "domain_tags": "Security", "difficulty_level": 4, "credits": 3, "theory_weight": 0.5, "description": "Blockchain fundamentals, smart contracts, and decentralized apps"},
            {"name": "Edge Computing", "domain_tags": "Cloud", "difficulty_level": 4, "credits": 3, "theory_weight": 0.5, "description": "Edge devices, fog computing, and real-time analytics"},
            {"name": "Data Visualization", "domain_tags": "Data_Science", "difficulty_level": 2, "credits": 2, "theory_weight": 0.2, "description": "Tableau, PowerBI, and effective data storytelling"},
            {"name": "DevOps and CI/CD", "domain_tags": "Cloud", "difficulty_level": 3, "credits": 3, "theory_weight": 0.4, "description": "Continuous integration, deployment, Docker, and Kubernetes"},
            {"name": "Reinforcement Learning", "domain_tags": "AI", "difficulty_level": 5, "credits": 3, "theory_weight": 0.7, "description": "Markov decision processes, Q-learning, and RL applications"},
            {"name": "Quantum Computing Basics", "domain_tags": "AI", "difficulty_level": 5, "credits": 2, "theory_weight": 0.8, "description": "Qubits, quantum algorithms, and quantum programming"},
            {"name": "Robotics and Automation", "domain_tags": "AI", "difficulty_level": 4, "credits": 3, "theory_weight": 0.6, "description": "Sensors, actuators, and autonomous systems"},
            {"name": "Augmented and Virtual Reality", "domain_tags": "Web", "difficulty_level": 4, "credits": 3, "theory_weight": 0.5, "description": "AR/VR development, Unity, and immersive experiences"},
            {"name": "Ethical Hacking", "domain_tags": "Security", "difficulty_level": 4, "credits": 3, "theory_weight": 0.6, "description": "Penetration testing, vulnerability analysis, and cyber defense"},
            {"name": "Internet of Things (IoT) Applications", "domain_tags": "Networks", "difficulty_level": 3, "credits": 3, "theory_weight": 0.5, "description": "IoT protocols, sensors, and smart devices"},
            {"name": "Software Project Management", "domain_tags": "Web", "difficulty_level": 3, "credits": 2, "theory_weight": 0.3, "description": "Agile, Scrum, Kanban, and project delivery"},
            {"name": "Database Security", "domain_tags": "DBMS", "difficulty_level": 4, "credits": 2, "theory_weight": 0.6, "description": "SQL injection, access control, and secure database design"},
            {"name": "Parallel and Distributed Computing", "domain_tags": "Cloud", "difficulty_level": 4, "credits": 3, "theory_weight": 0.7, "description": "Parallel algorithms, distributed systems, and cloud clusters"},
            {"name": "Data Mining", "domain_tags": "Data_Science", "difficulty_level": 3, "credits": 3, "theory_weight": 0.5, "description": "Pattern discovery, clustering, and association rules"},
            {"name": "Wireless Sensor Networks", "domain_tags": "Networks", "difficulty_level": 4, "credits": 3, "theory_weight": 0.6, "description": "WSN protocols, energy efficiency, and applications"},
            {"name": "Information Retrieval", "domain_tags": "AI", "difficulty_level": 3, "credits": 2, "theory_weight": 0.4, "description": "Search engines, ranking algorithms, and web mining"}
        ]
    
    def recommend_courses(self, roll_no: str, top_n: int = 5) -> dict:
        """
        Get course recommendations for a student based on their roll number
        
        Parameters:
        roll_no: Student roll number
        top_n: Number of top recommendations to return
        
        Returns:
        Dictionary with recommendations and analysis
        """
        print(f"🔍 Fetching data for roll number: {roll_no}")
        
        # Fetch student data
        student_data = self.fetcher.fetch_student_data(roll_no)
        if not student_data:
            return {"error": "Failed to fetch student data"}
        
        # Extract student info
        student_info = self.fetcher.extract_student_info(student_data)
        print(f"✅ Found student: {student_info['name']} ({student_info['branch']})")
        print(f"📊 CGPA: {student_info['cgpa']}")
        
        # Analyze strengths and weaknesses
        analysis = self.fetcher.identify_strengths_weaknesses(student_data)
        print(f"\n💪 Strengths: {', '.join(analysis['strengths'])}")
        print(f"📈 Areas to improve: {', '.join(analysis['weaknesses'])}")
        
        # Get semester trend
        trend = self.fetcher.get_semester_trend(student_data)
        if trend:
            trend_emoji = "📈" if trend["improving"] else "📉"
            print(f"{trend_emoji} Recent performance trend: {'Improving' if trend['improving'] else 'Declining'}")
        
        # Prepare student data for prediction
        student_pred_data = {
            "cgpa": student_info["cgpa"],
            "attendance": student_info["attendance"],
            "previous_avg": student_info["previous_avg"],
            "branch_code": student_info["branch"]
        }
        
        # Predict grades for all available courses
        print(f"\n🎯 Predicting performance for {len(self.available_courses)} courses...")
        course_predictions = []
        
        for course in self.available_courses:
            course_data = {
                "difficulty_level": course["difficulty_level"],
                "credits": course["credits"],
                "theory_weight": course["theory_weight"],
                "domain_tags": course["domain_tags"]
            }

            leetcode = 0.2 % 100
            
            # Get interest level based on domain performance
            domain = course["domain_tags"]
            interest_score = analysis["domain_scores"].get(domain, 5.0)
            
            # Map score (0-10) to interest level (1-10 scale)
            interests_data = [domain if interest_score >= 7 else ""]
            
            # Predict grade
            predicted_grade_value = self.predictor.predict_grade(
                student_pred_data,
                course_data,
                interests_data
            )

            print(leetcode)
            
            # Convert grade to letter
            if predicted_grade_value >= 9.0:
                grade_letter = "O"
            elif predicted_grade_value >= 8.0:
                grade_letter = "A"
            elif predicted_grade_value >= 7.0:
                grade_letter = "B+"
            elif predicted_grade_value >= 6.0:
                grade_letter = "B"
            else:
                grade_letter = "C"
            
            course_predictions.append({
                "course_name": course["name"],
                "domain": domain,
                "predicted_grade": predicted_grade_value,
                "grade_letter": grade_letter,
                "difficulty": course["difficulty_level"],
                "credits": course["credits"],
                "description": course["description"],
                "match_score": interest_score,
                "confidence": "high" if predicted_grade_value >= 8.0 else "medium" if predicted_grade_value >= 7.0 else "low"
            })
        
        # Sort by predicted grade
        course_predictions.sort(key=lambda x: x["predicted_grade"], reverse=True)
        
        # Get top recommendations
        top_recommendations = course_predictions[:top_n]
        
        print(f"\n🎓 Top {top_n} Course Recommendations:\n")
        print("=" * 80)
        
        for i, rec in enumerate(top_recommendations, 1):
            print(f"\n{i}. {rec['course_name']}")
            print(f"   Domain: {rec['domain']} | Difficulty: {rec['difficulty']}/5 | Credits: {rec['credits']}")
            print(f"   Predicted Grade: {rec['predicted_grade']:.2f} ({rec['grade_letter']})")
            print(f"   Match Score: {rec['match_score']:.1f}/10")
            print(f"   {rec['description']}")
        
        return {
            "student": student_info,
            "analysis": analysis,
            "trend": trend,
            "recommendations": top_recommendations,
            "all_predictions": course_predictions
        }

def main():
    """Main function for testing"""
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python course_recommender.py <roll_number>")
        print("Example: python course_recommender.py 22eg105c25")
        return
    
    roll_no = sys.argv[1]
    
    try:
        recommender = CourseRecommender()
        result = recommender.recommend_courses(roll_no)
        
        if "error" in result:
            print(f"❌ Error: {result['error']}")
        else:
            print("\n" + "=" * 80)
            print("✅ Recommendation complete!")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
