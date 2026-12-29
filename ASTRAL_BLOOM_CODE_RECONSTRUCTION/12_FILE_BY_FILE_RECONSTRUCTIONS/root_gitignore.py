"""Code representation of source file: .gitignore

Source blob: 186973e6beaead7f42a729813fc75f520d2351c7
Source revision: 01f310af2160ffc4573ba1d66cdc46a8e3818135
Representation: behavioural_model (ignore-policy catalogue)

The source excludes model artefacts, secrets, logs, dependency directories,
Python cache files, OS metadata, nested Gemi Git metadata, and Gemini runtime
credentials/configuration. Existing tracked files are not removed by ignore
rules; that distinction matters for the secret-looking files present in the
source tree.
"""
SOURCE_PATH = ".gitignore"

RULE_GROUPS = {
    "models": ("*.safetensors", "*.onnx", "*.safetensors.index.json", "tokenizer.model"),
    "secrets": (".env", ".elevenlabs_key", ".elevenlabs_workspace_id"),
    "logs": ("*.log", "**/logs/"),
    "dependencies": ("**/node_modules/", "**/google-cloud-sdk/"),
    "python": ("**/__pycache__/", "*.pyc"),
    "system": (".DS_Store", "Thumbs.db"),
    "nested_git": ("Gemi/.git",),
    "gemini_runtime": (".gemini/", "gha-creds-*.json"),
}

def all_rules():
    return tuple(rule for group in RULE_GROUPS.values() for rule in group)

def explain():
    return {
        "source": SOURCE_PATH,
        "groups": {name: list(rules) for name, rules in RULE_GROUPS.items()},
        "important_semantics": (
            "Git ignore rules prevent untracked matching files from being added; "
            "they do not untrack files already committed."
        ),
        "security_observation": (
            "The source tree inventory contains paths named .env, .elevenlabs_key, "
            "and .elevenlabs_workspace_id despite these ignore rules. Their values "
            "are intentionally not reproduced here."
        ),
    }
