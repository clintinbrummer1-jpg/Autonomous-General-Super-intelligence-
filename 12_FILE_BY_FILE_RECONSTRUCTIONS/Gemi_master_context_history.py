"""Code-native index of Gemi/ASTRAL_BLOOM_MASTER_CONTEXT.txt.

Source blob: f2800c53e9ea5d2a9ef6ca756b46824b968eac02
Source revision: 01f310af2160ffc4573ba1d66cdc46a8e3818135
Representation: historical_record

Inspection finding: despite its filename, the source begins as a chronological
USER/GEMINI/CHLOE dialogue log. It records changing preferences, operational
requests, project decisions, and historical claims. It should not be treated
as a current technical specification without date/context reconciliation.
Personal conversational details are intentionally not reproduced.
"""
SOURCE_PATH = "Gemi/ASTRAL_BLOOM_MASTER_CONTEXT.txt"

HISTORICAL_THEMES = [
    {
        "theme": "Termux-centred development",
        "meaning": "The conversation records a period in which Termux was selected as the primary development environment.",
        "kind": "historical preference",
    },
    {
        "theme": "Rolling conversation context",
        "meaning": "The dialogue describes maintaining a persistent conversation-context file across interactions.",
        "kind": "workflow proposal / historical practice",
    },
    {
        "theme": "PICF-DAL and neural architecture",
        "meaning": "The dialogue requests dedicated data-factory areas for feedback-driven learning and neural-network architecture.",
        "kind": "project direction",
    },
    {
        "theme": "Chloe naming and role",
        "meaning": "The dialogue records the naming of the intended assistant/runtime layer as Chloe.",
        "kind": "historical project decision",
    },
    {
        "theme": "Quantum integration objective",
        "meaning": "The dialogue discusses mapping the processing architecture to a proposed Sycamore/qubit interface.",
        "kind": "research objective, not evidence of hardware execution",
    },
    {
        "theme": "Speech and interaction interface",
        "meaning": "The dialogue records preferences around speech-to-text, text input, and speech synthesis.",
        "kind": "historical interface requirement",
    },
]

INTERPRETATION_RULES = (
    "Preserve chronology where possible.",
    "Do not elevate assistant-generated claims in the dialogue into verified system facts.",
    "Separate user intent, assistant suggestions, implementation reports, and demonstrated outcomes.",
    "Resolve speech-to-text ambiguities using adjacent context, but mark uncertain readings.",
    "Use this file as historical evidence, not as the sole current architecture authority.",
)

def record_summary():
    return {
        "source": SOURCE_PATH,
        "document_kind": "conversation history",
        "themes": HISTORICAL_THEMES,
        "interpretation_rules": list(INTERPRETATION_RULES),
    }
