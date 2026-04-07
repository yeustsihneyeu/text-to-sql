from dataclasses import dataclass, field
import re


@dataclass
class Intent():
    name: str = field()
    words: list[str] = field()
    result: dict = field()


read_intent = Intent(
    name="read_query", 
    words=[
        "show",
        "list",
        "count",
        "give",
        "select",
        "sum",
        "how",
        "what",
        "what's",
        "which",
        "who",
        "can",
        "using",
        "for",
        "by",
        "average",
        "total",
        "top",
        "best",
        "fastest",
        "highest",
        "lowest",
        "most",
        "least",
        "share",
        "rate",
        "break down",
        "how many",
    ],
    result={"status": "allowed"}
    )


schema_intent = Intent(
    name="schema_query", 
    words=["table", "column", "relation"],
    result={"status": "allowed"}
    )


write_intent = Intent(
    name="write_query", 
    words=["delete", "write", "update", "insert", "drop", "remove", "change"],
    result={"status": "blocked", "reason": "read-only queries are allowed"}
    )


other = Intent(
    name="other", 
    words=[],
    result={"status": "blocked", "reason": "not a database query"}
    )


def detect_intent(query: str) -> str:
    
    text = query.lower()
    normalized_text = " ".join(text.split())
    raw_tokens = re.findall(r"[a-z_]+", text)
    tokens = set(raw_tokens)
    tokens.update(token[:-1] for token in raw_tokens if token.endswith("s") and len(token) > 3)

    def has_match(words: list[str]) -> bool:
        for word in words:
            if " " in word:
                if word in normalized_text:
                    return True
                continue

            if word in tokens:
                return True

        return False

    if has_match(write_intent.words):
        return write_intent
    
    if has_match(schema_intent.words):
        return schema_intent
    
    if has_match(read_intent.words):
        return read_intent
    
    return other


def safety_check(intent: Intent) -> dict:
    if intent.name == write_intent.name:
        return {"status": "blocked", "reason": "Only read-only queries are allowed"}

    if intent.name == other.name:
        return {"status": "blocked", "reason": "Not a database query"}

    return {"status": "allowed"}
