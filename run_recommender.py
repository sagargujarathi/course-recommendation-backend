"""
Course Recommendation System Runner
Usage: python run_recommender.py <roll_number>
Example: python run_recommender.py 22eg105c25
"""

import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from course_recommender import main

if __name__ == "__main__":
    main()
