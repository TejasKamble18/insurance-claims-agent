"""
AI-powered field extraction using Claude API
"""
import json
import os
from typing import Dict, Any
from anthropic import Anthropic


class ClaudeFieldExtractor:
    """Extract structured fields from FNOL documents using Claude AI"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize Claude extractor
        
        Args:
            api_key: Anthropic API key (if None, reads from ANTHROPIC_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("Anthropic API key is required. Set ANTHROPIC_API_KEY environment variable.")
        
        self.client = Anthropic(api_key=self.api_key)
        self.model = "claude-sonnet-4-20250514"
    
    def extract_fields(self, document_text: str) -> Dict[str, Any]:
        """
        Extract structured fields from document text
        
        Args:
            document_text: Raw text from FNOL document
            
        Returns:
            Dictionary with extracted fields
        """
        
        extraction_prompt = f"""You are an expert insurance claims processor. Extract ALL relevant information from this First Notice of Loss (FNOL) document into a structured JSON format.

DOCUMENT TEXT:
{document_text}

Extract the following information (use null if not found):

1. POLICY INFORMATION:
   - policy_number
   - policyholder_name
   - effective_date
   - insured_location_code

2. INCIDENT INFORMATION:
   - date (format: YYYY-MM-DD if possible)
   - time
   - location (full address or description)
   - description (detailed description of accident)
   - police_report_number

3. INVOLVED PARTIES (list all):
   For each party provide:
   - name
   - role (insured/driver/owner/claimant/third_party/witness)
   - contact_phone
   - contact_email
   - address

4. ASSET DETAILS (vehicles or property):
   For each asset provide:
   - asset_type (vehicle/property)
   - asset_id (VIN for vehicles)
   - make
   - model
   - year
   - estimated_damage (numeric value only, no currency symbols)
   - damage_description

5. OTHER REQUIRED FIELDS:
   - claim_type (property/injury/collision/comprehensive/etc)
   - initial_estimate (total estimated damage in numeric format)
   - attachments_mentioned (list any documents mentioned)

CRITICAL INSTRUCTIONS:
- Return ONLY valid JSON, no other text
- Use null for missing values
- Convert all dates to YYYY-MM-DD format if possible
- Extract numeric values without currency symbols (25000 not $25,000)
- Be thorough - extract every detail mentioned
- If multiple people or vehicles are mentioned, include all of them

Return the JSON in this exact structure:
{{
  "policy_info": {{
    "policy_number": "...",
    "policyholder_name": "...",
    "effective_date": "...",
    "insured_location_code": "..."
  }},
  "incident_info": {{
    "date": "...",
    "time": "...",
    "location": "...",
    "description": "...",
    "police_report_number": "..."
  }},
  "involved_parties": [
    {{
      "name": "...",
      "role": "...",
      "contact_phone": "...",
      "contact_email": "...",
      "address": "..."
    }}
  ],
  "asset_details": [
    {{
      "asset_type": "...",
      "asset_id": "...",
      "make": "...",
      "model": "...",
      "year": "...",
      "estimated_damage": 0.0,
      "damage_description": "..."
    }}
  ],
  "claim_type": "...",
  "initial_estimate": 0.0,
  "attachments_mentioned": []
}}"""

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=4000,
                messages=[
                    {"role": "user", "content": extraction_prompt}
                ]
            )
            
            # Extract JSON from response
            response_text = message.content[0].text
            
            # Try to parse JSON
            # Sometimes Claude wraps JSON in markdown code blocks
            if "```json" in response_text:
                json_str = response_text.split("```json")[1].split("```")[0].strip()
            elif "```" in response_text:
                json_str = response_text.split("```")[1].split("```")[0].strip()
            else:
                json_str = response_text.strip()
            
            extracted_data = json.loads(json_str)
            return extracted_data
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse JSON from Claude response: {str(e)}\nResponse: {response_text}")
        except Exception as e:
            raise Exception(f"Error calling Claude API: {str(e)}")
    
    def validate_extraction(self, extracted_data: Dict[str, Any]) -> bool:
        """
        Validate that extracted data has required structure
        
        Args:
            extracted_data: Extracted fields dictionary
            
        Returns:
            True if valid structure
        """
        required_keys = [
            "policy_info",
            "incident_info",
            "involved_parties",
            "asset_details",
            "claim_type",
            "initial_estimate"
        ]
        
        return all(key in extracted_data for key in required_keys)
