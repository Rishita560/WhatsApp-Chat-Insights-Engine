from app.database.database import Base, engine

# Import all models
from app.models.user import User
from app.models.chat import Chat
from app.models.message import Message
from app.models.analysis_result import AnalysisResult

print("Creating tables...")

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")