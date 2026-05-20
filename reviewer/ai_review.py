from pathlib import Path


def read_code(file_path):
    return Path(file_path).read_text(encoding="utf-8", errors="ignore")


def format_points(points, fallback):
    if not points:
        return fallback
    return "\n".join(f"- {point}" for point in points)


def analyze_code(file_path):
    code = read_code(file_path)
    lines = code.splitlines()
    lowered = code.lower()

    quality = []
    optimization = []
    security = []
    best_practices = []
    bugs = []

    if len(lines) > 300:
        quality.append("This file is large. Split it into smaller modules or helper functions.")
    else:
        quality.append("File size is manageable and easy to review.")

    long_lines = [str(index + 1) for index, line in enumerate(lines) if len(line) > 100]
    if long_lines:
        quality.append(f"Long lines found near line: {', '.join(long_lines[:8])}.")

    if "print(" in code:
        quality.append("Debug print statements found. Use logging for real applications.")

    if "select *" in lowered:
        optimization.append("Avoid SELECT * queries. Select only the required columns.")
    if ".all()" in code and "Paginator" not in code:
        optimization.append("Large querysets may need pagination or filtering.")
    if not optimization:
        optimization.append("No obvious optimization issue found in this first scan.")

    risky_patterns = {
        "eval(": "Avoid eval(). It can execute unsafe input.",
        "exec(": "Avoid exec(). It can execute unsafe input.",
        "shell=true": "Avoid shell=True unless input is fully controlled.",
        "csrf_exempt": "Avoid disabling CSRF protection on user-facing forms.",
        "password": "Check that passwords or secrets are not hard-coded.",
        "secret_key": "Move secret keys to environment variables.",
    }
    for pattern, message in risky_patterns.items():
        if pattern in lowered:
            security.append(message)
    if not security:
        security.append("No high-risk security pattern found in this first scan.")

    if "def " in code and '"""' not in code and "'''" not in code:
        best_practices.append("Add docstrings or short comments for important functions.")
    if "try:" in code and "except Exception" in code:
        best_practices.append("Catch specific exceptions instead of broad Exception where possible.")
    if not best_practices:
        best_practices.append("Basic readability and structure look fine.")

    if "todo" in lowered or "fixme" in lowered:
        bugs.append("TODO/FIXME comments found. Review them before production.")
    if "none." in lowered:
        bugs.append("Possible None access pattern found. Validate before attribute access.")
    if "==" in code and "true" in lowered:
        bugs.append("Boolean comparisons can often be simplified.")
    if not bugs:
        bugs.append("No obvious bug pattern found in this first scan.")

    issue_count = len(long_lines) + len(security) + len(bugs)
    score = max(40, min(100, 100 - issue_count * 6))

    return {
        "quality_review": format_points(quality, "Code quality looks good."),
        "optimization_suggestions": format_points(optimization, "No optimization suggestions."),
        "security_warnings": format_points(security, "No security warnings."),
        "best_practices": format_points(best_practices, "Best practices look good."),
        "bug_detection": format_points(bugs, "No bugs detected."),
        "summary_score": score,
    }
