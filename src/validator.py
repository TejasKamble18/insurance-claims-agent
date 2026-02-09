"""
Claim validation and routing logic
"""
from typing import Dict, List, Any, Tuple
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.settings import (
    FAST_TRACK_THRESHOLD,
    FRAUD_KEYWORDS,
    MANDATORY_FIELDS,
    SPECIALIST_CLAIM_TYPES
)


class ClaimValidator:
    """Validate and route insurance claims"""
    
    def __init__(self):
        self.fast_track_threshold = FAST_TRACK_THRESHOLD
        self.fraud_keywords = FRAUD_KEYWORDS
        self.mandatory_fields = MANDATORY_FIELDS
        self.specialist_claim_types = SPECIALIST_CLAIM_TYPES
    
    def identify_missing_fields(self, extracted_data: Dict[str, Any]) -> List[str]:
        """
        Identify missing mandatory fields
        
        Args:
            extracted_data: Extracted fields from document
            
        Returns:
            List of missing field names
        """
        missing = []
        
        # Check policy info
        policy_info = extracted_data.get("policy_info", {})
        if not policy_info.get("policy_number"):
            missing.append("policy_number")
        if not policy_info.get("policyholder_name"):
            missing.append("policyholder_name")
        
        # Check incident info
        incident_info = extracted_data.get("incident_info", {})
        if not incident_info.get("date"):
            missing.append("date_of_loss")
        if not incident_info.get("location"):
            missing.append("location_of_loss")
        if not incident_info.get("description"):
            missing.append("description_of_accident")
        
        # Check claim type
        if not extracted_data.get("claim_type"):
            missing.append("claim_type")
        
        # Check estimated damage
        initial_estimate = extracted_data.get("initial_estimate")
        if initial_estimate is None or initial_estimate == 0:
            missing.append("estimated_damage")
        
        return missing
    
    def check_fraud_indicators(self, extracted_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Check for fraud indicators in the claim
        
        Args:
            extracted_data: Extracted fields from document
            
        Returns:
            Tuple of (has_fraud_indicators, list_of_found_keywords)
        """
        found_keywords = []
        
        # Check description for fraud keywords
        description = extracted_data.get("incident_info", {}).get("description", "")
        if description:
            description_lower = description.lower()
            for keyword in self.fraud_keywords:
                if keyword.lower() in description_lower:
                    found_keywords.append(keyword)
        
        # Check damage descriptions
        asset_details = extracted_data.get("asset_details", [])
        for asset in asset_details:
            damage_desc = asset.get("damage_description", "")
            if damage_desc:
                damage_lower = damage_desc.lower()
                for keyword in self.fraud_keywords:
                    if keyword.lower() in damage_lower and keyword not in found_keywords:
                        found_keywords.append(keyword)
        
        return len(found_keywords) > 0, found_keywords
    
    def requires_specialist(self, extracted_data: Dict[str, Any]) -> bool:
        """
        Check if claim requires specialist handling
        
        Args:
            extracted_data: Extracted fields from document
            
        Returns:
            True if specialist required
        """
        claim_type = extracted_data.get("claim_type", "")
        if claim_type:
            claim_type_lower = claim_type.lower()
            for specialist_type in self.specialist_claim_types:
                if specialist_type.lower() in claim_type_lower:
                    return True
        
        # Also check if any involved parties have injuries mentioned
        incident_desc = extracted_data.get("incident_info", {}).get("description", "")
        if incident_desc:
            injury_indicators = ["injury", "injured", "hurt", "medical", "hospital", "ambulance"]
            desc_lower = incident_desc.lower()
            for indicator in injury_indicators:
                if indicator in desc_lower:
                    return True
        
        return False
    
    def route_claim(self, extracted_data: Dict[str, Any], missing_fields: List[str]) -> Tuple[str, str]:
        """
        Determine routing decision and reasoning
        
        Args:
            extracted_data: Extracted fields from document
            missing_fields: List of missing mandatory fields
            
        Returns:
            Tuple of (route, reasoning)
        """
        reasons = []
        
        # Priority 1: Missing mandatory fields
        if missing_fields:
            route = "Manual Review"
            reasons.append(f"Missing mandatory fields: {', '.join(missing_fields)}")
            return route, " | ".join(reasons)
        
        # Priority 2: Fraud indicators
        has_fraud, fraud_keywords = self.check_fraud_indicators(extracted_data)
        if has_fraud:
            route = "Investigation Queue"
            reasons.append(f"Fraud indicators detected: {', '.join(fraud_keywords)}")
            return route, " | ".join(reasons)
        
        # Priority 3: Injury claims -> Specialist
        if self.requires_specialist(extracted_data):
            route = "Specialist Queue"
            reasons.append("Claim involves injury or requires specialist assessment")
            return route, " | ".join(reasons)
        
        # Priority 4: Fast-track based on amount
        initial_estimate = extracted_data.get("initial_estimate", 0)
        if initial_estimate and initial_estimate < self.fast_track_threshold:
            route = "Fast-Track"
            reasons.append(f"Estimated damage (${initial_estimate:,.2f}) is below fast-track threshold (${self.fast_track_threshold:,.2f})")
        else:
            route = "Standard Processing"
            reasons.append(f"Estimated damage (${initial_estimate:,.2f}) requires standard processing workflow")
        
        return route, " | ".join(reasons)
    
    def validate_and_route(self, extracted_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Complete validation and routing process
        
        Args:
            extracted_data: Extracted fields from document
            
        Returns:
            Complete processing result with routing decision
        """
        # Identify missing fields
        missing_fields = self.identify_missing_fields(extracted_data)
        
        # Determine routing
        route, reasoning = self.route_claim(extracted_data, missing_fields)
        
        # Build result
        result = {
            "extractedFields": extracted_data,
            "missingFields": missing_fields,
            "recommendedRoute": route,
            "reasoning": reasoning
        }
        
        return result
