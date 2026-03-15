"""
Vercel Serverless Function Wrapper for Flask App
This file allows the Flask app to run on Vercel's serverless platform
"""

import sys
import os

# Add parent directory to path to import app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

# Vercel expects the app to be exported as 'app'
# The Flask app will be automatically handled by Vercel's Python runtime
