"""مولّد تلقائياً — مكتبة json_logic_qubit لـ APL.

مكتبة json_logic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_logic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_LOGIC_QUBIT_FUNCS = {
    "جسون_لوجيك_أضف_وبيراتيون": "json_logic.add_operation",
    "جسون_لوجيك_جسون_لوجيك": "json_logic.jsonLogic",
    "جسون_لوجيك_رم_وبيراتيون": "json_logic.rm_operation",
    "جسون_لوجيك_رول_ليك": "json_logic.rule_like",
    "جسون_لوجيك_هل_لوجيك": "json_logic.is_logic",
    "جسون_لوجيك_وسيس_بيانات": "json_logic.uses_data",
}

JSON_LOGIC_QUBIT_CONSTS = {
}

IMPORT_MODULES = ['json_logic']
IMPORT_CHECK = r"(?<![\w.])(?:json_logic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_LOGIC_QUBIT_HELP = [
    "# json_logic_qubit - مكتبة json_logic للغة APL",
]

_JSON_LOGIC_QUBIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_logic_qubit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_LOGIC_QUBIT_CONSTS:
        return JSON_LOGIC_QUBIT_CONSTS[word]
    if word in JSON_LOGIC_QUBIT_FUNCS:
        return JSON_LOGIC_QUBIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_LOGIC_QUBIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_LOGIC_QUBIT_TOKEN.sub(_json_logic_qubit_replace, text)
