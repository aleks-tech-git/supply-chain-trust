import re, sys, difflib
POPULAR = ["requests", "flask", "django", "numpy", "pandas", "urllib3", "boto3",
           "setuptools", "pyyaml", "cryptography", "jinja2", "click", "pytest"]
bad = False
for line in open("requirements.txt"):
    name = re.split(r"[=<>!~\[ ;]", line.strip())[0].lower()
    if not name:
        continue
    for pkg in POPULAR:
        if name != pkg and difflib.SequenceMatcher(None, name, pkg).ratio() >= 0.85:
            print(f"TYPOSQUATTING-VERDACHT: '{name}' sieht aus wie '{pkg}'")
            bad = True
sys.exit(1 if bad else 0)
