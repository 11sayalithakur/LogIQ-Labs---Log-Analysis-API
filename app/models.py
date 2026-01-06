from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# Request DTOs (like incoming DTOs)
class LogFilterParams(BaseModel):
    level: Optional[str] = None
    component: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None

# Response DTOs (like @JsonResponse)
class LogEntry(BaseModel):
    log_id: str
    timestamp: datetime
    level: str
    component: str
    message: str

class LogStats(BaseModel):
    total_entries: int
    per_level: dict[str, int]
    per_component: dict[str, int]

class PaginatedResponse(BaseModel):
    logs: list[LogEntry]
    total: int
    page: int
    size: int
    has_next: bool