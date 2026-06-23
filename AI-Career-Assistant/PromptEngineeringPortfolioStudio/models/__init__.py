from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .prompt import Prompt
from .prompt_version import PromptVersion
from .prompt_evaluation import PromptEvaluation
from .best_prompt import BestPrompt
from .activity import Activity
from .skill import Skill
from .project import Project
from .achievement import Achievement
