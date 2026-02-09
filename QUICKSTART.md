# ⚡ Quick Start Guide

Get up and running with the Insurance Claims Processing Agent in 5 minutes!

## 🎯 Prerequisites

- Python 3.8 or higher
- Anthropic API key ([Get free credits here](https://console.anthropic.com/))

## 🚀 Installation (2 minutes)

### Option A: Automated Setup (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/insurance-claims-agent.git
cd insurance-claims-agent

# 2. Run the setup script
./setup.sh

# 3. Add your API key to .env file
nano .env  # or use any text editor
# Add: ANTHROPIC_API_KEY=your_key_here
```

### Option B: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Setup environment
cp .env.example .env
# Edit .env and add your API key
```

## 🎬 First Run (1 minute)

### Test with a single sample document:

```bash
python src/main.py --file data/sample_fnol_1.txt
```

You should see output like this:
```
============================================================
Processing: sample_fnol_1.txt
============================================================

[1/3] Extracting text from document...
✓ Extracted 823 characters

[2/3] Extracting structured fields using AI...
✓ Fields extracted successfully

[3/3] Validating and routing claim...

============================================================
PROCESSING RESULTS
============================================================

🎯 Recommended Route: Fast-Track
📋 Reasoning: Estimated damage ($1,850.00) is below fast-track threshold

✓ All mandatory fields present

📄 Key Information:
  • Policy #: AUTO-2024-987654
  • Policyholder: Sarah Johnson
  • Date of Loss: 01/20/2026
  • Claim Type: Property Damage - Collision
  • Estimated Damage: $1,850.00

============================================================
```

## 🎯 Process All Sample Documents

```bash
# Process all 5 sample documents at once
python src/main.py --batch data/ --output-dir results/

# Check the results
ls results/
# You'll see: sample_fnol_1_result.json, sample_fnol_2_result.json, etc.
```

## 📊 View a Result File

```bash
cat results/sample_fnol_1_result.json
```

You'll see structured JSON output:
```json
{
  "extractedFields": {
    "policy_info": {
      "policy_number": "AUTO-2024-987654",
      "policyholder_name": "Sarah Johnson"
    },
    "incident_info": {
      "date": "2026-01-20",
      "location": "1234 Main Street, Los Angeles, CA 90001"
    },
    "claim_type": "Property Damage",
    "initial_estimate": 1850.0
  },
  "missingFields": [],
  "recommendedRoute": "Fast-Track",
  "reasoning": "Estimated damage ($1,850.00) is below threshold"
}
```

## 🧪 Run Tests

```bash
# Make sure everything works correctly
pytest tests/ -v
```

You should see:
```
test_validator.py::TestClaimValidator::test_identify_missing_fields_complete PASSED
test_validator.py::TestClaimValidator::test_check_fraud_indicators_positive PASSED
test_validator.py::TestClaimValidator::test_route_claim_fast_track PASSED
...
============ 13 passed in 0.52s ============
```

## 🎨 Run the Demo

```bash
# See all features without using API credits
python demo.py
```

## 📝 Process Your Own Documents

1. **Add your FNOL document** to the `data/` folder
2. **Run the processor**:
   ```bash
   python src/main.py --file data/your_document.pdf --output results/your_result.json
   ```
3. **Check the result** in `results/your_result.json`

## 🎓 Understanding the Sample Documents

The project includes 5 carefully crafted sample documents demonstrating different scenarios:

| File | Scenario | Expected Route | Why? |
|------|----------|----------------|------|
| `sample_fnol_1.txt` | Simple parking damage | **Fast-Track** | Low value ($1,850) |
| `sample_fnol_2.txt` | T-bone collision with injuries | **Specialist Queue** | Bodily injury claim |
| `sample_fnol_3.txt` | Suspicious late-night accident | **Investigation Queue** | Fraud indicators |
| `sample_fnol_4.txt` | Incomplete information | **Manual Review** | Missing required fields |
| `sample_fnol_5.txt` | Multi-vehicle collision | **Standard Processing** | High value ($28,750) |

## 🔧 Common Issues

### "ANTHROPIC_API_KEY not found"
**Solution**: Make sure you've created the `.env` file and added your API key:
```bash
echo "ANTHROPIC_API_KEY=your_key_here" > .env
```

### "Module not found" errors
**Solution**: Activate your virtual environment:
```bash
source venv/bin/activate  # On macOS/Linux
venv\Scripts\activate     # On Windows
```

### "Permission denied" on setup.sh
**Solution**: Make the script executable:
```bash
chmod +x setup.sh
```

## 🎯 Next Steps

Now that you're up and running:

1. **Read the full README.md** for detailed documentation
2. **Explore the code** in the `src/` directory
3. **Customize settings** in `config/settings.py`
4. **Add your own test data** and experiment
5. **Run the full test suite** with coverage reporting

## 💡 Pro Tips

1. **Save API credits**: Use the `demo.py` script to showcase features without making API calls
2. **Batch processing**: Process multiple files at once with `--batch` flag
3. **Custom thresholds**: Edit `config/settings.py` to adjust routing rules
4. **Add keywords**: Extend fraud detection by adding keywords to settings
5. **JSON output**: Results are in clean JSON format ready for integration

## 📚 Learn More

- **Full Documentation**: See [README.md](README.md)
- **API Reference**: See [README.md#api-reference](README.md#api-reference)
- **Architecture**: See [README.md#architecture](README.md#architecture)
- **Testing**: See [README.md#testing](README.md#testing)

## 🆘 Getting Help

- 📧 **Email**: your.email@example.com
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/insurance-claims-agent/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/yourusername/insurance-claims-agent/discussions)

---

**🎉 You're all set! Start processing claims with AI!**
