# Test file to verify autocomplete is working
from flask import Flask
from supabase import create_client
from sqlalchemy import create_engine
from celery import Celery
from openai import OpenAI

# Try typing after the dot - you should see autocomplete suggestions
app = Flask(__name__)
app.

