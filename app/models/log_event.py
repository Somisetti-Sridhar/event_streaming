from pydantic import BaseModel
from datetime import datetime

class LogEvent(BaseModel):

    service: str
    level: str
    message: str
    timestamp: datetime