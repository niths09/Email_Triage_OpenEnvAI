import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from openenv.core.env_server import create_fastapi_app
from email_triage_env_environment import EmailTriageEnvironment
from models import EmailTriageAction, EmailTriageObservation

app = create_fastapi_app(EmailTriageEnvironment, EmailTriageAction, EmailTriageObservation)