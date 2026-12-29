"""Code representation of Gemi/ARCHITECTURAL_NUMERICAL_INDEX.json.

Source blob: 8b05f6d8584044fea46fdf05cfaa5f98e1d9f082
Source revision: 01f310af2160ffc4573ba1d66cdc46a8e3818135
Representation: behavioural_model / data-quality analysis

The source JSON contains one broad list of numeric tokens under the key
'M athematical formulas ' (including its original whitespace). It is not a
typed schema or a mapping from each number to a named architectural concept.
Consequently this representation records the observed shape and validation
requirements rather than inventing meanings for individual numbers.
"""
SOURCE_PATH = "Gemi/ARCHITECTURAL_NUMERICAL_INDEX.json"
SOURCE_TOP_LEVEL_KEY = "Mathematical formulas "
SOURCE_VALUE_KIND = "ordered list of numeric values"

def validate_payload(payload: dict) -> list[str]:
    problems = []
    if list(payload) != [SOURCE_TOP_LEVEL_KEY]:
        problems.append("Unexpected top-level key or key ordering.")
    values = payload.get(SOURCE_TOP_LEVEL_KEY)
    if not isinstance(values, list):
        problems.append("Expected a list of numeric tokens.")
        return problems
    for index, value in enumerate(values):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            problems.append(f"Item {index} is not a numeric value.")
    return problems

def interpretation_limits():
    return {
        "established": [
            "The file is a large ordered numeric collection.",
            "Values include repeated integers, decimals, and dates/quantities represented numerically.",
        ],
        "not_established": [
            "The semantic meaning of each number.",
            "A one-to-one mapping between numbers and principalities or tensor spaces.",
            "That repeated values are errors rather than meaningful repetitions.",
        ],
        "recommended_next_step": (
            "Cross-reference each numeric occurrence against the source documents "
            "that define its meaning before assigning semantic labels."
        ),
    }
