import os
import glob
from datetime import datetime
from typing import Generator, List, Dict, Optional
from pathlib import Path

class LogParser:
    def __init__(self, log_dir: str = "./logs"):
        self.log_dir = log_dir
        
    def parse_log_line(self, line: str, filename: str, line_num: int) -> Optional[Dict]:
        """
        Parse a single log line.
        Format: Timestamp\tLevel\tComponent\tMessage
        Returns: Dict with log_id, timestamp, level, component, message
        """
        try:
            if not line.strip():
                return None
                
            parts = line.strip().split('\t')
            if len(parts) != 4:
                return None
                
            timestamp_str, level, component, message = parts
            
            # Parse timestamp 
            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
            
            # Generate unique ID
            log_id = f"{filename}:{line_num}"
            
            return {
                "log_id": log_id,
                "timestamp": timestamp,
                "level": level,
                "component": component,
                "message": message
            }
        except Exception as e:
            # Log parsing error 
            return None
    
    def read_log_files(self) -> Generator[Dict, None, None]:
        """
        Read all log files in directory.
        Yields parsed log entries one by one (memory efficient for large files).
        """
        log_files = glob.glob(os.path.join(self.log_dir, "*.log"))
        
        if not log_files:
            # Fallback: look for any text file
            log_files = glob.glob(os.path.join(self.log_dir, "*.txt"))
        
        for file_path in log_files:
            filename = os.path.basename(file_path)
            with open(file_path, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, 1):
                    parsed = self.parse_log_line(line, filename, line_num)
                    if parsed:
                        yield parsed
    
    def load_all_logs(self) -> List[Dict]:
        """
        Load all logs into memory (for smaller files).
        """
        return list(self.read_log_files())
    
    def filter_logs(self, logs: List[Dict], 
                   level: Optional[str] = None,
                   component: Optional[str] = None,
                   start_time: Optional[datetime] = None,
                   end_time: Optional[datetime] = None) -> List[Dict]:
        """
        Filter logs based on criteria.
        """
        filtered = logs
        
        if level:
            filtered = [log for log in filtered if log['level'] == level]
        
        if component:
            filtered = [log for log in filtered if log['component'] == component]
        
        if start_time:
            filtered = [log for log in filtered if log['timestamp'] >= start_time]
        
        if end_time:
            filtered = [log for log in filtered if log['timestamp'] <= end_time]
        
        return filtered
    
    def calculate_stats(self, logs: List[Dict]) -> Dict:
        """
        Calculate statistics from logs.
        """
        total = len(logs)
        
        per_level = {}
        per_component = {}
        
        for log in logs:
            # Count by level
            level = log['level']
            per_level[level] = per_level.get(level, 0) + 1
            
            # Count by component
            component = log['component']
            per_component[component] = per_component.get(component, 0) + 1
        
        return {
            "total_entries": total,
            "per_level": per_level,
            "per_component": per_component
        }

# Singleton instance (like @Service)
log_parser = LogParser()