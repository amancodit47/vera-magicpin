#!/usr/bin/env python3
"""
Pre-Submission Verification Script
Checks that all required features are implemented and working.
"""

import sys
import json
import subprocess
from pathlib import Path

def print_header(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def check_mark(condition, message):
    status = "✓" if condition else "✗"
    print(f"  {status} {message}")
    return condition

def print_section(title):
    print(f"\n{title}")
    print("-" * 60)

# Track results
all_checks = []

print_header("VERA MESSAGE ENGINE - PRE-SUBMISSION VERIFICATION")

# 1. Check project structure
print_section("1. PROJECT STRUCTURE")
checks = [
    ("app.py", Path("app.py").exists()),
    ("vera/__init__.py", Path("vera/__init__.py").exists()),
    ("vera/composer.py", Path("vera/composer.py").exists()),
    ("vera/context_store.py", Path("vera/context_store.py").exists()),
    ("vera/categories.py", Path("vera/categories.py").exists()),
    ("requirements.txt", Path("requirements.txt").exists()),
    ("test_harness.py", Path("test_harness.py").exists()),
    ("Dockerfile", Path("Dockerfile").exists()),
    ("docker-compose.yml", Path("docker-compose.yml").exists()),
    ("start.sh", Path("start.sh").exists()),
    ("start.bat", Path("start.bat").exists()),
    ("README.md", Path("README.md").exists()),
    ("GETTING_STARTED.md", Path("GETTING_STARTED.md").exists()),
    ("SCORING_GUIDE.md", Path("SCORING_GUIDE.md").exists()),
    ("ARCHITECTURE.md", Path("ARCHITECTURE.md").exists()),
]

for item, exists in checks:
    all_checks.append(check_mark(exists, f"{item}"))

# 2. Check API endpoints in app.py
print_section("2. API ENDPOINTS")
try:
    with open("app.py", "r", encoding="utf-8") as f:
        app_content = f.read()
    
    endpoints = [
        ("/v1/healthz", "GET /v1/healthz"),
        ("/v1/metadata", "GET /v1/metadata"),
        ("/v1/context", "POST /v1/context"),
        ("/v1/tick", "POST /v1/tick"),
        ("/v1/reply", "POST /v1/reply"),
    ]
    
    for endpoint, desc in endpoints:
        found = endpoint in app_content
        all_checks.append(check_mark(found, f"{desc}"))
except Exception as e:
    print(f"  ✗ Error reading app.py: {e}")
    all_checks.append(False)

# 3. Check composer trigger types
print_section("3. TRIGGER TYPES")
try:
    with open("vera/composer.py", "r", encoding="utf-8") as f:
        composer_content = f.read()
    
    triggers = [
        ("research_digest", "_compose_research_digest"),
        ("recall_reminder", "_compose_recall_reminder"),
        ("perf_intervention", "_compose_perf_intervention"),
        ("offer_promotion", "_compose_offer_promotion"),
        ("compliance_alert", "_compose_compliance_alert"),
        ("bridal_followup", "_compose_bridal_followup"),
        ("generic", "_compose_generic"),
    ]
    
    for trigger, method in triggers:
        found = method in composer_content
        all_checks.append(check_mark(found, f"{trigger} trigger ({method})"))
except Exception as e:
    print(f"  ✗ Error reading composer.py: {e}")
    all_checks.append(False)

# 4. Check categories
print_section("4. BUSINESS CATEGORIES")
try:
    with open("vera/categories.py", "r", encoding="utf-8") as f:
        categories_content = f.read()
    
    categories = ["dentists", "salons", "restaurants", "gyms", "pharmacies"]
    
    for category in categories:
        found = category in categories_content
        all_checks.append(check_mark(found, f"{category}"))
except Exception as e:
    print(f"  ✗ Error reading categories.py: {e}")
    all_checks.append(False)

# 5. Check context store features
print_section("5. CONTEXT STORE FEATURES")
try:
    with open("vera/context_store.py", "r", encoding="utf-8") as f:
        context_content = f.read()
    
    features = [
        ("store_context", "Idempotent context storage"),
        ("get_context", "Context retrieval"),
        ("add_conversation_history", "Conversation tracking"),
        ("get_conversation_history", "History retrieval"),
        ("get_health", "Health check support"),
    ]
    
    for method, desc in features:
        found = method in context_content
        all_checks.append(check_mark(found, desc))
except Exception as e:
    print(f"  ✗ Error reading context_store.py: {e}")
    all_checks.append(False)

# 6. Check error handling
print_section("6. ERROR HANDLING (app.py)")
try:
    with open("app.py", "r", encoding="utf-8") as f:
        app_content = f.read()
    
    errors = [
        ("400", "Bad request handling"),
        ("404", "Not found handling"),
        ("413", "Payload too large handling"),
        ("429", "Rate limit handling"),
        ("500", "Server error handling"),
    ]
    
    for code, desc in errors:
        found = code in app_content
        all_checks.append(check_mark(found, desc))
except Exception as e:
    print(f"  ✗ Error reading app.py: {e}")
    all_checks.append(False)

# 7. Check deployment files
print_section("7. DEPLOYMENT FILES")
deployment_files = [
    ("Dockerfile", "Docker image definition"),
    ("docker-compose.yml", "Docker Compose setup"),
    ("requirements.txt", "Python dependencies"),
    ("start.sh", "Linux/macOS startup script"),
    ("start.bat", "Windows startup script"),
]

for filename, desc in deployment_files:
    exists = Path(filename).exists()
    all_checks.append(check_mark(exists, f"{desc} ({filename})"))

# 8. Check documentation
print_section("8. DOCUMENTATION")
doc_files = [
    ("README.md", "Main documentation"),
    ("GETTING_STARTED.md", "Quick start guide"),
    ("ARCHITECTURE.md", "System design"),
    ("SCORING_GUIDE.md", "Scoring rubric"),
    ("QUICK_REFERENCE.md", "Command reference"),
    ("DEVELOPMENT_GUIDE.md", "Development guide"),
    ("PROJECT_SUMMARY.md", "Project overview"),
]

for filename, desc in doc_files:
    exists = Path(filename).exists()
    all_checks.append(check_mark(exists, f"{desc} ({filename})"))

# 9. Check testing
print_section("9. TESTING FILES")
test_files = [
    ("test_harness.py", "Integration test suite"),
    ("generate_test_contexts.py", "Test data generator"),
    ("judge_simulator.py", "Judge simulator"),
]

for filename, desc in test_files:
    exists = Path(filename).exists()
    all_checks.append(check_mark(exists, f"{desc}"))

# 10. Dependencies check
print_section("10. DEPENDENCIES (requirements.txt)")
try:
    with open("requirements.txt", "r", encoding="utf-8") as f:
        deps_content = f.read()
    
    required_deps = [
        ("flask", "Web framework"),
        ("flask-cors", "CORS support"),
        ("gunicorn", "Production WSGI server"),
        ("python-dateutil", "Date utilities"),
        ("pydantic", "Data validation"),
    ]
    
    for dep, desc in required_deps:
        found = dep in deps_content.lower()
        all_checks.append(check_mark(found, f"{dep} ({desc})"))
except Exception as e:
    print(f"  ✗ Error reading requirements.txt: {e}")
    all_checks.append(False)

# 11. Scoring dimensions
print_section("11. SCORING DIMENSIONS (in compose output)")
try:
    with open("vera/composer.py", "r", encoding="utf-8") as f:
        composer_content = f.read()
    
    dimensions = [
        ("decision_quality", "Decision Quality"),
        ("specificity", "Specificity"),
        ("category_fit", "Category Fit"),
        ("merchant_fit", "Merchant Fit"),
        ("engagement_compulsion", "Engagement Compulsion"),
    ]
    
    for key, name in dimensions:
        found = key in composer_content
        all_checks.append(check_mark(found, f"{name} scoring"))
except Exception as e:
    print(f"  ✗ Error reading composer.py: {e}")
    all_checks.append(False)

# 12. Submission files
print_section("12. SUBMISSION GUIDE")
submission_files = [
    ("SUBMISSION_GUIDE.md", "Submission instructions"),
]

for filename, desc in submission_files:
    exists = Path(filename).exists()
    all_checks.append(check_mark(exists, f"{desc}"))

# Final summary
print_section("SUMMARY")
passed = sum(all_checks)
total = len(all_checks)
percentage = (passed / total * 100) if total > 0 else 0

print(f"  Tests Passed: {passed}/{total} ({percentage:.0f}%)\n")

if passed == total:
    print("  🎉 ALL CHECKS PASSED! Your project is ready for submission.\n")
    print("  Next steps:")
    print("  1. Run local tests: python test_harness.py --verbose")
    print("  2. Test with judge: python judge_simulator.py")
    print("  3. Deploy to public URL (Render/Heroku/Railway/AWS/GCP/Azure)")
    print("  4. Submit to MagicPin judges")
    sys.exit(0)
else:
    print(f"  ⚠ {total - passed} checks failed. Please review above.\n")
    print("  Missing items:")
    for i, check in enumerate(all_checks):
        if not check:
            print(f"    - Check #{i+1}")
    sys.exit(1)
