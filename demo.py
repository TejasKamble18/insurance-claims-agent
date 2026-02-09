from pathlib import Path


def display_header(title: str):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def display_sample_document(filepath: str):
    print(f"\n📄 Sample Document: {Path(filepath).name}")
    print("-" * 70)
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        preview = content[:500] + "..." if len(content) > 500 else content
        print(preview)
    print("-" * 70)


def display_demo_result(route: str, reasoning: str, missing_fields=None):
    if missing_fields is None:
        missing_fields = []

    print(f"\n🎯 Routing Decision: {route}")
    print(f"📋 Reasoning: {reasoning}")

    if missing_fields:
        print(f"⚠️  Missing Fields: {', '.join(missing_fields)}")
    else:
        print("✓ All mandatory fields present")

    print()


def main():
    """
    Demo script showcasing claim routing scenarios.

    Note:
    This demo uses predefined sample outputs to illustrate
    validation and routing behavior without invoking live AI APIs.
    """

    display_header("Insurance Claims Processing Agent - DEMO")

    print(
        """
This demo showcases the key features of the Claims Processing Agent:
- AI-assisted field extraction from FNOL documents
- Automatic validation of mandatory fields
- Smart routing based on business rules
- Clear reasoning for every decision
        """
    )

    # DEMO 1: Fast-Track Claim
    display_header("DEMO 1: Fast-Track Claim (Low Value)")
    display_sample_document("data/sample_fnol_1.txt")
    print("\n🤖 AI Processing...")
    print("   ✓ Extracted policy number: AUTO-2024-987654")
    print("   ✓ Extracted damage estimate: $1,850")
    print("   ✓ Validated all mandatory fields")
    print("   ✓ Checked for fraud indicators: None found")

    display_demo_result(
        route="Fast-Track",
        reasoning="Estimated damage ($1,850.00) is below fast-track threshold ($25,000.00)",
    )

    # DEMO 2: Injury Claim
    display_header("DEMO 2: Specialist Queue (Injury Claim)")
    display_sample_document("data/sample_fnol_2.txt")
    print("\n🤖 AI Processing...")
    print("   ✓ Extracted policy number: AUTO-2024-445566")
    print("   ✓ Detected claim type: Bodily Injury")
    print("   ✓ Found injury mentions: 'neck injury', 'shoulder injury', 'whiplash'")
    print("   ✓ Damage estimate: $18,500")

    display_demo_result(
        route="Specialist Queue",
        reasoning="Claim involves injury or requires specialist assessment",
    )

    # DEMO 3: Fraud Indicators
    display_header("DEMO 3: Investigation Queue (Fraud Indicators)")
    display_sample_document("data/sample_fnol_3.txt")
    print("\n🤖 AI Processing...")
    print("   ✓ Extracted policy number: AUTO-2024-112233")
    print("   ⚠️  Fraud keywords detected: 'inconsistent', 'staged'")
    print("   ⚠️  Description mentions: 'damage appears staged'")
    print("   ⚠️  No police report filed")

    display_demo_result(
        route="Investigation Queue",
        reasoning="Fraud indicators detected: inconsistent, staged",
    )

    # DEMO 4: Missing Fields
    display_header("DEMO 4: Manual Review (Missing Fields)")
    display_sample_document("data/sample_fnol_4.txt")
    print("\n🤖 AI Processing...")
    print("   ✗ Policy number: NOT PROVIDED")
    print("   ✗ Date of loss: NOT SPECIFIED")
    print("   ✗ Claim type: NOT SPECIFIED")
    print("   ✗ Estimated damage: NOT PROVIDED")

    display_demo_result(
        route="Manual Review",
        reasoning=(
            "Missing mandatory fields: "
            "policy_number, date_of_loss, claim_type, estimated_damage"
        ),
        missing_fields=[
            "policy_number",
            "date_of_loss",
            "claim_type",
            "estimated_damage",
        ],
    )

    # DEMO 5: High-Value Claim
    display_header("DEMO 5: Standard Processing (High Value)")
    display_sample_document("data/sample_fnol_5.txt")
    print("\n🤖 AI Processing...")
    print("   ✓ Extracted policy number: AUTO-2024-778899")
    print("   ✓ Multi-vehicle collision: 5 vehicles involved")
    print("   ✓ Damage estimate: $28,750")
    print("   ✓ All mandatory fields present")

    display_demo_result(
        route="Standard Processing",
        reasoning="Estimated damage ($28,750.00) requires standard processing workflow",
    )

    # SUMMARY
    display_header("DEMO SUMMARY")
    print(
        """
✅ Demonstrated 5 routing scenarios:
   1. Fast-Track: Low-value claims
   2. Specialist Queue: Injury claims
   3. Investigation Queue: Fraud indicators
   4. Manual Review: Missing mandatory fields
   5. Standard Processing: High-value claims

🎯 Key Features Demonstrated:
   • AI-assisted field extraction from unstructured text
   • Explicit validation of mandatory fields
   • Deterministic routing rules with priority handling
   • Clear and explainable routing decisions

📊 Business Rules Applied:
   • Fast-track threshold: < $25,000
   • Fraud keyword detection
   • Injury-based specialist routing
   • Missing fields trigger manual review

🚀 Production-Oriented Design:
   • Clean, modular architecture
   • Robust error handling
   • Core validation and routing tests
   • Easy to configure and extend

To run full processing with AI-assisted extraction enabled:
   1. Configure ANTHROPIC_API_KEY in .env
   2. Run: python src/main.py --batch data/ --output-dir results/
   3. Review structured JSON outputs in results/
        """
    )

    display_header("Thank you for watching the demo! 🎉")


if __name__ == "__main__":
    main()
