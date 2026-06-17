"""Simulates phone/computer analysis."""
import random
from datetime import datetime, timedelta

class DigitalForensics:
    @staticmethod
    def analyze_device(device_type: str) -> dict:
        if device_type == "phone":
            return {
                "calls": [f"Call to {random.randint(100000,999999)} at {datetime.now() - timedelta(hours=random.randint(1,12))}"],
                "messages": ["Suspicious text: 'Meet me at the warehouse'"],
                "location": "Last known: 123 Main St"
            }
        elif device_type == "computer":
            return {
                "emails": ["Email with attachment: 'confidential.pdf'"],
                "files": ["deleted_file_recovered.exe"],
                "logs": ["Login at 3:15 AM from unknown IP"]
            }
        return {}