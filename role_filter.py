import pandas as pd
from typing import Optional, List
from datetime import datetime, timedelta

class RoleFilter:
    """Handles role-based access control for student data"""
    
    def __init__(self, data: pd.DataFrame):
        self.original_data = data.copy()
        self.filtered_data = data.copy()
        self.current_class = None
        self.current_region = None
    
    def set_admin_role(self, admin_class: str, admin_region: str) -> None:
        """Set the admin's class and region for filtering"""
        self.current_class = admin_class
        self.current_region = admin_region
        self.apply_role_filter()
    
    def apply_role_filter(self) -> pd.DataFrame:
        """Apply role-based filtering to the data"""
        if self.current_class is None or self.current_region is None:
            # If no role is set, return empty DataFrame
            self.filtered_data = pd.DataFrame(columns=self.original_data.columns)
            return self.filtered_data
        
        # Filter by class and region
        mask = (
            (self.original_data['class'] == self.current_class) &
            (self.original_data['region'] == self.current_region)
        )
        
        self.filtered_data = self.original_data[mask].copy()
        return self.filtered_data
    
    def get_filtered_data(self) -> pd.DataFrame:
        """Get the currently filtered data"""
        return self.filtered_data.copy()
    
    def get_admin_info(self) -> dict:
        """Get information about the current admin role"""
        return {
            "class": self.current_class,
            "region": self.current_region,
            "record_count": len(self.filtered_data),
            "has_access": self.current_class is not None and self.current_region is not None
        }
    
    def reset_filters(self) -> None:
        """Reset all filters"""
        self.current_class = None
        self.current_region = None
        self.filtered_data = self.original_data.copy()
    
    def get_available_classes(self) -> List[str]:
        """Get list of available classes in the data"""
        return sorted(self.original_data['class'].unique().tolist())
    
    def get_available_regions(self) -> List[str]:
        """Get list of available regions in the data"""
        return sorted(self.original_data['region'].unique().tolist())
    
    def validate_role(self, admin_class: str, admin_region: str) -> bool:
        """Validate if the given class and region exist in the data"""
        valid_classes = self.get_available_classes()
        valid_regions = self.get_available_regions()
        
        return admin_class in valid_classes and admin_region in valid_regions
    
    def get_role_statistics(self) -> dict:
        """Get statistics for the current admin role"""
        if not self.get_admin_info()["has_access"]:
            return {"error": "No role set"}
        
        stats = {
            "total_students": len(self.filtered_data),
            "submitted_count": len(self.filtered_data[self.filtered_data['submission_status'] == 'Submitted']),
            "not_submitted_count": len(self.filtered_data[self.filtered_data['submission_status'] == 'Not Submitted']),
            "average_score": round(self.filtered_data['quiz_score'].mean(), 2) if len(self.filtered_data) > 0 else 0,
            "highest_score": self.filtered_data['quiz_score'].max() if len(self.filtered_data) > 0 else 0,
            "lowest_score": self.filtered_data['quiz_score'].min() if len(self.filtered_data) > 0 else 0,
            "submission_rate": round(
                len(self.filtered_data[self.filtered_data['submission_status'] == 'Submitted']) / len(self.filtered_data) * 100, 2
            ) if len(self.filtered_data) > 0 else 0
        }
        
        return stats
