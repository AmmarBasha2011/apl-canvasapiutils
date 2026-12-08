"""مولّد تلقائياً — مكتبة canvasapiutils لـ APL.

مكتبة canvasapiutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية canvasapiutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CANVASAPIUTILS_FUNCS = {
    "كانفاسابيوتيلس_برينت_قاموس": "canvasapiutils.print_dict",
    "كانفاسابيوتيلس_برينت_وبج": "canvasapiutils.print_obj",
    "كانفاسابيوتيلس_جلب_أيام_اجو": "canvasapiutils.get_days_ago",
    "كانفاسابيوتيلس_جلب_تاريخ_فروم_نص": "canvasapiutils.get_date_from_string",
    "كانفاسابيوتيلس_جلب_كورينت_اكاديميك_سنة": "canvasapiutils.get_current_academic_year",
    "كانفاسابيوتيلس_جلب_ينرولمينت_تيرم_يدس": "canvasapiutils.get_enrollment_term_ids",
    "كانفاسابيوتيلس_كانفاس_جلب": "canvasapiutils.canvas_get",
    "كانفاسابيوتيلس_ينيت_كانفاس": "canvasapiutils.init_canvas",
}

CANVASAPIUTILS_CONSTS = {
}

IMPORT_MODULES = ['canvasapiutils']
IMPORT_CHECK = r"(?<![\w.])(?:canvasapiutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CANVASAPIUTILS_HELP = [
    "# canvasapiutils - مكتبة canvasapiutils للغة APL",
]

_CANVASAPIUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _canvasapiutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CANVASAPIUTILS_CONSTS:
        return CANVASAPIUTILS_CONSTS[word]
    if word in CANVASAPIUTILS_FUNCS:
        return CANVASAPIUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CANVASAPIUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CANVASAPIUTILS_TOKEN.sub(_canvasapiutils_replace, text)
