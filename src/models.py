"""
Data models for insurance claims processing
"""
from typing import Optional, List
from pydantic import BaseModel, Field
from datetime import datetime


class PolicyInformation(BaseModel):
    """Policy-related information"""
    policy_number: Optional[str] = None
    policyholder_name: Optional[str] = None
    effective_date: Optional[str] = None
    insured_location_code: Optional[str] = None


class IncidentInformation(BaseModel):
    """Incident-related details"""
    date: Optional[str] = None
    time: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    police_report_number: Optional[str] = None


class InvolvedParty(BaseModel):
    """Information about involved parties"""
    name: Optional[str] = None
    role: Optional[str] = None  # claimant, third_party, driver, owner
    contact_phone: Optional[str] = None
    contact_email: Optional[str] = None
    address: Optional[str] = None


class AssetDetails(BaseModel):
    """Asset/Vehicle information"""
    asset_type: Optional[str] = None
    asset_id: Optional[str] = None  # VIN for vehicles
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[str] = None
    estimated_damage: Optional[float] = None
    damage_description: Optional[str] = None


class ExtractedFields(BaseModel):
    """All extracted fields from FNOL document"""
    policy_info: PolicyInformation = Field(default_factory=PolicyInformation)
    incident_info: IncidentInformation = Field(default_factory=IncidentInformation)
    involved_parties: List[InvolvedParty] = Field(default_factory=list)
    asset_details: List[AssetDetails] = Field(default_factory=list)
    claim_type: Optional[str] = None
    initial_estimate: Optional[float] = None
    attachments_mentioned: List[str] = Field(default_factory=list)


class ClaimProcessingResult(BaseModel):
    """Final output of claim processing"""
    extractedFields: dict
    missingFields: List[str]
    recommendedRoute: str
    reasoning: str
    confidence_score: Optional[float] = None
    processing_timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
