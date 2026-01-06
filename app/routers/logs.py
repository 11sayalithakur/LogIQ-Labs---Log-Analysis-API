from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from datetime import datetime
from ..parser import log_parser
from ..models import LogEntry, LogStats, PaginatedResponse

# Create router (like @RestController)
router = APIRouter(prefix="/logs", tags=["Logs"])

# In-memory cache (for demo)
# In production, use Redis or database
_logs_cache = None

def get_all_logs():
    """Lazy load logs into cache."""
    global _logs_cache
    if _logs_cache is None:
        _logs_cache = log_parser.load_all_logs()
    return _logs_cache

# Endpoint 1: GET /logs
@router.get("/", response_model=list[LogEntry])
async def get_logs(
    level: Optional[str] = Query(None, description="Filter by log level"),
    component: Optional[str] = Query(None, description="Filter by component"),
    start_time: Optional[datetime] = Query(None, description="Start timestamp"),
    end_time: Optional[datetime] = Query(None, description="End timestamp"),
    page: int = Query(1, ge=1, description="Page number"),
    size: int = Query(100, ge=1, le=1000, description="Page size")
):
    """
    Get all logs with optional filtering and pagination.
    """
    try:
        all_logs = get_all_logs()
        
        # Apply filters
        filtered_logs = log_parser.filter_logs(
            all_logs, level, component, start_time, end_time
        )
        
        # Pagination
        total = len(filtered_logs)
        start_idx = (page - 1) * size
        end_idx = start_idx + size
        
        paginated_logs = filtered_logs[start_idx:end_idx]
        
        # If you want to return pagination metadata:
        # return PaginatedResponse(
        #     logs=paginated_logs,
        #     total=total,
        #     page=page,
        #     size=size,
        #     has_next=end_idx < total
        # )
        
        return paginated_logs
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint 2: GET /logs/stats
@router.get("/stats", response_model=LogStats)
async def get_log_stats():
    """
    Get statistics about log data.
    """
    try:
        all_logs = get_all_logs()
        stats = log_parser.calculate_stats(all_logs)
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint 3: GET /logs/{log_id}
@router.get("/{log_id}", response_model=LogEntry)
async def get_log_by_id(log_id: str):
    """
    Get a specific log entry by ID.
    """
    try:
        all_logs = get_all_logs()
        
        # Find log by ID
        for log in all_logs:
            if log['log_id'] == log_id:
                return log
        
        # Not found
        raise HTTPException(
            status_code=404,
            detail=f"Log entry with ID '{log_id}' not found"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))