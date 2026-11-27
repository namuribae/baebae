"""Grading rules and input safety for the school rubric."""
import hashlib
import re

RUBRIC = [
    ("난제 탐색 및 분석", "난제의 현황·사례", "오늘날 인류가 직면한 난제를 하나 선정하고, 난제의 구체적인 현황이나 사례를 제시함."),
    ("난제 탐색 및 분석", "원인·해결 필요성", "해당 문제가 난제가 된 원인과 해결이 필요한 이유를 구체적으로 설명함."),
    ("융합과학기술 탐색 및 해결 방안 설계", "서로 다른 분야의 기술 2가지 이상", "선정한 난제 해결에 활용할 수 있는 서로 다른 분야의 과학기술을 2가지 이상 제시함."),
    ("융합과학기술 탐색 및 해결 방안 설계", "기술의 기능·원리와 활용", "제시한 과학기술의 기능이나 원리가 난제 해결에 어떻게 활용될 수 있는지 설명함."),
    ("융합과학기술 탐색 및 해결 방안 설계", "융합적 해결 방안 설계", "제시한 과학기술을 서로 연계하여 난제 해결을 위한 융합적 해결 방안을 구체적으로 설계함."),
    ("해결 방안 구체화", "해결 과정·원리", "설계한 해결 방안이 어떠한 과정이나 원리로 난제를 해결하는지 구체적으로 설명함."),
    ("해결 방안 구체화", "기대 효과", "설계한 해결 방안을 적용했을 때 기대되는 효과를 구체적으로 제시함."),
]

def checksum(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def valid_scores(scores) -> bool:
    return len(scores) == 7 and all(x in (0, 10) for x in scores)

def totals(scores):
    if not valid_scores(scores):
        return None
    return {"난제 탐색 및 분석": sum(scores[0:2]), "융합과학기술 탐색 및 해결 방안 설계": sum(scores[2:5]), "해결 방안 구체화": sum(scores[5:7]), "총점": sum(scores)}

def minimize_identifiers(text: str) -> str:
    """Best-effort replacement for explicit labels; does not guarantee anonymization."""
    text = re.sub(r'(?m)(학번\s*[:：]\s*)\d{4,8}', r'\1[비식별]', text)
    text = re.sub(r'(?m)(이름\s*[:：]\s*)[^\n]{1,24}', r'\1[비식별]', text)
    return text
