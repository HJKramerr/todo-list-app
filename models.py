from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task: 
    id: int 
    title: str
    description: str
    priority: str #eg, "High", "Medium", "Low"
    is_completed: bool = False
    created_at: datetime = datetime.now()