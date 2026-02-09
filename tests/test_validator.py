"""
Unit tests for Claims Processing Agent
"""
import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from validator import ClaimValidator


class TestClaimValidator:
    """Test ClaimValidator functionality"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.validator = ClaimValidator()
    
    def test_identify_missing_fields_complete(self):
        """Test with all mandatory fields present"""
        complete_data = {
            "policy_info": {
                "policy_number": "AUTO-123",
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": "2026-01-20",
                "location": "123 Main St",
                "description": "Rear-end collision"
            },
            "claim_type": "collision",
            "initial_estimate": 5000
        }
        
        missing = self.validator.identify_missing_fields(complete_data)
        assert len(missing) == 0
    
    def test_identify_missing_fields_incomplete(self):
        """Test with missing mandatory fields"""
        incomplete_data = {
            "policy_info": {
                "policy_number": None,
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": None,
                "location": "123 Main St",
                "description": None
            },
            "claim_type": None,
            "initial_estimate": 0
        }
        
        missing = self.validator.identify_missing_fields(incomplete_data)
        assert "policy_number" in missing
        assert "date_of_loss" in missing
        assert "description_of_accident" in missing
        assert "claim_type" in missing
        assert "estimated_damage" in missing
    
    def test_check_fraud_indicators_positive(self):
        """Test fraud detection with indicators present"""
        fraud_data = {
            "incident_info": {
                "description": "This accident seems inconsistent and possibly fraudulent"
            },
            "asset_details": [
                {
                    "damage_description": "Damage appears staged"
                }
            ]
        }
        
        has_fraud, keywords = self.validator.check_fraud_indicators(fraud_data)
        assert has_fraud is True
        assert "inconsistent" in keywords
        assert "fraudulent" in keywords
        assert "staged" in keywords
    
    def test_check_fraud_indicators_negative(self):
        """Test fraud detection with no indicators"""
        clean_data = {
            "incident_info": {
                "description": "Simple rear-end collision at traffic light"
            },
            "asset_details": [
                {
                    "damage_description": "Rear bumper dent"
                }
            ]
        }
        
        has_fraud, keywords = self.validator.check_fraud_indicators(clean_data)
        assert has_fraud is False
        assert len(keywords) == 0
    
    def test_requires_specialist_injury(self):
        """Test specialist requirement for injury claims"""
        injury_data = {
            "claim_type": "bodily injury",
            "incident_info": {
                "description": "Collision with injuries"
            }
        }
        
        requires = self.validator.requires_specialist(injury_data)
        assert requires is True
    
    def test_requires_specialist_property_only(self):
        """Test specialist requirement for property-only claims"""
        property_data = {
            "claim_type": "property damage",
            "incident_info": {
                "description": "Minor fender bender, no injuries"
            }
        }
        
        requires = self.validator.requires_specialist(property_data)
        assert requires is False
    
    def test_route_claim_fast_track(self):
        """Test routing to fast-track"""
        low_value_data = {
            "policy_info": {
                "policy_number": "AUTO-123",
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": "2026-01-20",
                "location": "123 Main St",
                "description": "Minor scratch"
            },
            "claim_type": "property",
            "initial_estimate": 1500,
            "asset_details": []
        }
        
        route, reasoning = self.validator.route_claim(low_value_data, [])
        assert route == "Fast-Track"
        assert "below fast-track threshold" in reasoning
    
    def test_route_claim_manual_review(self):
        """Test routing to manual review for missing fields"""
        incomplete_data = {
            "policy_info": {},
            "incident_info": {},
            "claim_type": None,
            "initial_estimate": 0
        }
        
        missing = ["policy_number", "date_of_loss"]
        route, reasoning = self.validator.route_claim(incomplete_data, missing)
        assert route == "Manual Review"
        assert "Missing mandatory fields" in reasoning
    
    def test_route_claim_investigation(self):
        """Test routing to investigation queue"""
        fraud_data = {
            "policy_info": {
                "policy_number": "AUTO-123",
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": "2026-01-20",
                "location": "123 Main St",
                "description": "The accident seems fraudulent and staged"
            },
            "claim_type": "collision",
            "initial_estimate": 5000,
            "asset_details": []
        }
        
        route, reasoning = self.validator.route_claim(fraud_data, [])
        assert route == "Investigation Queue"
        assert "Fraud indicators" in reasoning
    
    def test_route_claim_specialist(self):
        """Test routing to specialist queue"""
        injury_data = {
            "policy_info": {
                "policy_number": "AUTO-123",
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": "2026-01-20",
                "location": "123 Main St",
                "description": "Collision with injuries reported"
            },
            "claim_type": "injury",
            "initial_estimate": 15000,
            "asset_details": []
        }
        
        route, reasoning = self.validator.route_claim(injury_data, [])
        assert route == "Specialist Queue"
        assert "injury" in reasoning.lower()
    
    def test_route_claim_standard_processing(self):
        """Test routing to standard processing"""
        standard_data = {
            "policy_info": {
                "policy_number": "AUTO-123",
                "policyholder_name": "John Doe"
            },
            "incident_info": {
                "date": "2026-01-20",
                "location": "123 Main St",
                "description": "Multi-vehicle collision"
            },
            "claim_type": "collision",
            "initial_estimate": 28000,
            "asset_details": []
        }
        
        route, reasoning = self.validator.route_claim(standard_data, [])
        assert route == "Standard Processing"
        assert "standard processing workflow" in reasoning


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
