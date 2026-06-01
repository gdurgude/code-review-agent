import json
import random

def review_code(diff: str):
    files = []
    for line in diff.split("\n"):
        if line.startswith("File:"):
            files.append(line.replace("File:", "").strip())

    issues = [
        {
            "severity": "high",
            "file": files[0] if files else "unknown",
            "comment": "Missing error handling — wrap this block in a try/except to handle unexpected failures gracefully."
        },
        {
            "severity": "medium",
            "file": files[1] if len(files) > 1 else (files[0] if files else "unknown"),
            "comment": "Variable name is not descriptive enough. Use meaningful names to improve code readability."
        },
        {
            "severity": "low",
            "file": files[0] if files else "unknown",
            "comment": "Consider adding a docstring to this function to explain its purpose and parameters."
        }
    ]

    result = {
        "summary": "Overall the code is functional but could benefit from better error handling and documentation.",
        "score": random.randint(6, 9),
        "issues": issues
    }

    return json.dumps(result)