"""Security-redacted representation of source file: .env

Source blob: fc01116ba28c0f6ef3d9d7a5930dd4d54cfd7379
Source revision: 01f310af2160ffc4573ba1d66cdc46a8e3818135
Representation: security_redacted

The source file is tracked in Git despite being excluded by .gitignore.
No source values, variable values, tokens, or credentials are reproduced.
Treat any credential in this file as potentially exposed and rotate it.
"""
SOURCE_PATH = ".env"
SOURCE_BLOB_SHA = "fc01116ba28c0f6ef3d9d7a5930dd4d54cfd7379"
SECURITY_STATUS = "tracked secret-bearing candidate; values intentionally withheld"
RECOMMENDED_ACTIONS = (
    "Identify credential providers without printing secret values.",
    "Rotate any active credentials.",
    "Remove the file from tracking and, if appropriate, clean repository history.",
    "Use environment injection or a local untracked secrets file going forward.",
)
