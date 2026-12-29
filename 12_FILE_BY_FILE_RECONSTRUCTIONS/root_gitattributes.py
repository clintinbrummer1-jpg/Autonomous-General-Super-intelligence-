"""Code representation of source file: .gitattributes

Source blob: 52373fe24473b1aa44333d318f578ae6bf04b49b
Source revision: 01f310af2160ffc4573ba1d66cdc46a8e3818135
Representation: faithful_translation (policy model)

The source assigns Git LFS filters to model weights, archives, tensor/data
formats, generated event files, and other large/binary asset patterns.
This Python representation makes that policy inspectable; it does not replace
Git's attribute engine.
"""
from fnmatch import fnmatch

SOURCE_PATH = ".gitattributes"
LFS_PATTERNS = (
    "*.7z", "*.arrow", "*.bin", "*.bz2", "*.ckpt", "*.ftz", "*.gz",
    "*.h5", "*.joblib", "*.lfs.*", "*.mlmodel", "*.model", "*.msgpack",
    "*.npy", "*.npz", "*.onnx", "*.ot", "*.parquet", "*.pb", "*.pickle",
    "*.pkl", "*.pt", "*.pth", "*.rar", "*.safetensors", "saved_model/**/*",
    "*.tar.*", "*.tar", "*.tflite", "*.tgz", "*.wasm", "*.xz", "*.zip",
    "*.zst", "*tfevents*", "tokenizer.json",
)

def uses_git_lfs(path: str) -> bool:
    """Approximate the source pattern policy for a repository-relative path."""
    normalized = path.replace("\\", "/")
    return any(fnmatch(normalized, pattern) for pattern in LFS_PATTERNS)

def policy_summary() -> dict:
    return {
        "source": SOURCE_PATH,
        "purpose": "Route large model, archive, tensor, and binary assets through Git LFS.",
        "pattern_count": len(LFS_PATTERNS),
        "patterns": list(LFS_PATTERNS),
        "caveat": "fnmatch is an explanatory approximation, not a full Git attributes parser.",
    }
