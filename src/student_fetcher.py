import requests
import json
from typing import Dict, List, Optional

class StudentDataFetcher:
    """Fetch student academic data from CampX API"""
    
    def __init__(self):
        self.base_url = "https://api.campx.in/exams/student-results/external"
        self.headers = {
            "accept": "application/json, text/plain, */*",
            "accept-language": "en-US,en;q=0.9",
            "sec-ch-ua": '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
            "sec-ch-ua-mobile": "?0",
            "sec-ch-ua-platform": '"Windows"',
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "same-site",
            "x-api-version": "2",
            "x-institution-code": "aupulse",
            "x-tenant-id": "aupulse",
            "Referer": "https://aupulse.campx.in/"
        }
    
    def fetch_student_data(self, roll_no: str) -> Optional[Dict]:
        """
        Fetch student data from CampX API
        
        Parameters:
        roll_no: Student roll number (e.g., "22eg105c25")
        
        Returns:
        Dictionary containing student data or None if error
        """
        try:
            params = {
                "examType": "general",
                "rollNo": roll_no
            }
            
            response = requests.get(
                self.base_url,
                headers=self.headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"❌ Error: API returned status code {response.status_code}")
                return None
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching student data: {e}")
            return None
    
    def extract_student_info(self, data: Dict) -> Dict:
        """
        Extract relevant student information for prediction
        
        Returns:
        Dictionary with student profile data
        """
        if not data:
            return None
        
        # Extract basic info
        student_info = {
            "name": data["student"]["fullName"],
            "roll_no": data["student"]["rollNo"],
            "branch": data["program"]["branchCode"],
            "cgpa": float(data["cgpa"]),
        }
        
        # Calculate average attendance (assuming it's tracked somewhere)
        # For now, we'll estimate based on performance
        student_info["attendance"] = 85.0  # Default value
        
        # Get previous semester average (last completed semester's SGPA)
        if data["results"]:
            last_sem = data["results"][-1]
            student_info["previous_avg"] = float(last_sem["sgpa"])
        else:
            student_info["previous_avg"] = student_info["cgpa"]
        
        return student_info
    
    def analyze_subject_performance(self, data: Dict) -> Dict:
        """
        Analyze student's performance across different subject domains
        
        Returns:
        Dictionary with domain-wise performance analysis
        """
        if not data:
            return None
        
        # Domain mapping based on subject keywords
        domain_mapping = {
            "AI": ["artificial intelligence", "ai", "machine learning", "ml", "deep learning"],
            "ML": ["machine learning", "ml", "data science", "data mining"],
            "Data_Science": ["data science", "data", "statistics", "probability"],
            "Web": ["web", "html", "css", "javascript", "react", "node"],
            "DBMS": ["database", "dbms", "sql", "nosql"],
            "Networks": ["network", "networking", "cn", "computer network"],
            "Security": ["security", "cryptography", "cyber"],
            "Cloud": ["cloud", "aws", "azure", "distributed"]
        }
        
        # Analyze performance by domain
        domain_performance = {domain: [] for domain in domain_mapping.keys()}
        
        for semester in data["results"]:
            for subject_result in semester["subjectsResults"]:
                subject_name = subject_result["subject"]["name"].lower()
                grade_points = subject_result["consideredGrade"]["gradePoints"]
                
                # Map subject to domains
                for domain, keywords in domain_mapping.items():
                    if any(keyword in subject_name for keyword in keywords):
                        domain_performance[domain].append(grade_points)
        
        # Calculate average performance per domain
        domain_avg = {}
        for domain, scores in domain_performance.items():
            if scores:
                domain_avg[domain] = sum(scores) / len(scores)
            else:
                domain_avg[domain] = 0
        
        return domain_avg
    
    def identify_strengths_weaknesses(self, data: Dict) -> Dict:
        """
        Identify student's strengths and weaknesses based on grades
        
        Returns:
        Dictionary with strengths and weaknesses
        """
        domain_performance = self.analyze_subject_performance(data)
        
        if not domain_performance:
            return {"strengths": [], "weaknesses": []}
        
        # Sort domains by performance
        sorted_domains = sorted(
            domain_performance.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        # Top 3 domains are strengths, bottom 3 are weaknesses
        strengths = [domain for domain, score in sorted_domains[:3] if score > 0]
        weaknesses = [domain for domain, score in sorted_domains[-3:] if score > 0]
        
        return {
            "strengths": strengths,
            "weaknesses": weaknesses,
            "domain_scores": domain_performance
        }
    
    def get_semester_trend(self, data: Dict) -> Dict:
        """
        Analyze semester-wise performance trend
        
        Returns:
        Dictionary with trend analysis
        """
        if not data or not data["results"]:
            return None
        
        semesters = []
        sgpas = []
        
        for sem in data["results"]:
            semesters.append(sem["semNo"])
            sgpas.append(float(sem["sgpa"]))
        
        # Calculate trend
        if len(sgpas) >= 2:
            recent_trend = sgpas[-1] - sgpas[-2]
            overall_trend = sgpas[-1] - sgpas[0]
        else:
            recent_trend = 0
            overall_trend = 0
        
        return {
            "semesters": semesters,
            "sgpas": sgpas,
            "recent_trend": recent_trend,
            "overall_trend": overall_trend,
            "improving": recent_trend > 0
        }
