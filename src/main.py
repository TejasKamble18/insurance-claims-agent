"""
Main Claims Processing Agent
"""
import json
import os
import sys
from pathlib import Path
from typing import Dict, Any
from datetime import datetime

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pdf_extractor import extract_text_from_file
from field_extractor import ClaudeFieldExtractor
from validator import ClaimValidator


class ClaimsProcessingAgent:
    """Main agent for processing insurance claims"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize the claims processing agent
        
        Args:
            api_key: Anthropic API key (optional, reads from env if not provided)
        """
        self.field_extractor = ClaudeFieldExtractor(api_key=api_key)
        self.validator = ClaimValidator()
    
    def process_claim(self, file_path: str, output_path: str = None) -> Dict[str, Any]:
        """
        Process a single FNOL document
        
        Args:
            file_path: Path to FNOL document (PDF or TXT)
            output_path: Optional path to save JSON output
            
        Returns:
            Processing result dictionary
        """
        print(f"\n{'='*60}")
        print(f"Processing: {Path(file_path).name}")
        print(f"{'='*60}")
        
        try:
            # Step 1: Extract text from document
            print("\n[1/3] Extracting text from document...")
            document_text = extract_text_from_file(file_path)
            print(f"✓ Extracted {len(document_text)} characters")
            
            # Step 2: Extract structured fields using AI
            print("\n[2/3] Extracting structured fields using AI...")
            extracted_data = self.field_extractor.extract_fields(document_text)
            print("✓ Fields extracted successfully")
            
            # Step 3: Validate and route
            print("\n[3/3] Validating and routing claim...")
            result = self.validator.validate_and_route(extracted_data)
            
            # Add metadata
            result["processing_timestamp"] = datetime.now().isoformat()
            result["source_file"] = str(Path(file_path).name)
            
            # Display results
            self._display_results(result)
            
            # Save to file if output path provided
            if output_path:
                self._save_result(result, output_path)
            
            return result
            
        except Exception as e:
            error_result = {
                "error": str(e),
                "source_file": str(Path(file_path).name),
                "processing_timestamp": datetime.now().isoformat()
            }
            print(f"\n✗ Error: {str(e)}")
            return error_result
    
    def process_batch(self, input_dir: str, output_dir: str = None) -> list:
        """
        Process multiple FNOL documents
        
        Args:
            input_dir: Directory containing FNOL documents
            output_dir: Directory to save results (optional)
            
        Returns:
            List of processing results
        """
        input_path = Path(input_dir)
        results = []
        
        # Find all supported files
        supported_extensions = ['.pdf', '.txt']
        files = [f for f in input_path.glob('*') if f.suffix.lower() in supported_extensions]
        
        if not files:
            print(f"No supported files found in {input_dir}")
            return results
        
        print(f"\nFound {len(files)} document(s) to process")
        
        for file_path in files:
            # Determine output path
            if output_dir:
                output_path = Path(output_dir) / f"{file_path.stem}_result.json"
                output_path.parent.mkdir(parents=True, exist_ok=True)
            else:
                output_path = None
            
            # Process the file
            result = self.process_claim(str(file_path), str(output_path) if output_path else None)
            results.append(result)
        
        return results
    
    def _display_results(self, result: Dict[str, Any]):
        """Display processing results in a formatted way"""
        print("\n" + "="*60)
        print("PROCESSING RESULTS")
        print("="*60)
        
        # Route and reasoning
        print(f"\n🎯 Recommended Route: {result['recommendedRoute']}")
        print(f"📋 Reasoning: {result['reasoning']}")
        
        # Missing fields
        if result['missingFields']:
            print(f"\n⚠️  Missing Fields: {', '.join(result['missingFields'])}")
        else:
            print(f"\n✓ All mandatory fields present")
        
        # Key extracted info
        extracted = result['extractedFields']
        print("\n📄 Key Information:")
        
        policy_info = extracted.get('policy_info', {})
        if policy_info.get('policy_number'):
            print(f"  • Policy #: {policy_info['policy_number']}")
        if policy_info.get('policyholder_name'):
            print(f"  • Policyholder: {policy_info['policyholder_name']}")
        
        incident_info = extracted.get('incident_info', {})
        if incident_info.get('date'):
            print(f"  • Date of Loss: {incident_info['date']}")
        
        if extracted.get('claim_type'):
            print(f"  • Claim Type: {extracted['claim_type']}")
        
        if extracted.get('initial_estimate'):
            print(f"  • Estimated Damage: ${extracted['initial_estimate']:,.2f}")
        
        print("\n" + "="*60)
    
    def _save_result(self, result: Dict[str, Any], output_path: str):
        """Save result to JSON file"""
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {output_path}")


def main():
    """Main entry point for CLI usage"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Autonomous Insurance Claims Processing Agent",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a single file
  python main.py --file data/sample_fnol.pdf --output results/output.json
  
  # Process all files in a directory
  python main.py --batch data/ --output-dir results/
  
  # Use custom API key
  python main.py --file data/sample.pdf --api-key YOUR_API_KEY
        """
    )
    
    parser.add_argument('--file', type=str, help='Path to single FNOL document')
    parser.add_argument('--batch', type=str, help='Directory containing multiple FNOL documents')
    parser.add_argument('--output', type=str, help='Output file path for single file processing')
    parser.add_argument('--output-dir', type=str, help='Output directory for batch processing')
    parser.add_argument('--api-key', type=str, help='Anthropic API key (or set ANTHROPIC_API_KEY env var)')
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.file and not args.batch:
        parser.error("Either --file or --batch must be specified")
    
    if args.file and args.batch:
        parser.error("Cannot specify both --file and --batch")
    
    try:
        # Initialize agent
        agent = ClaimsProcessingAgent(api_key=args.api_key)
        
        # Process
        if args.file:
            # Single file processing
            agent.process_claim(args.file, args.output)
        else:
            # Batch processing
            agent.process_batch(args.batch, args.output_dir)
        
        print("\n✓ Processing complete!")
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
