"""مولّد تلقائياً — مكتبة aiojobs لـ APL.

مكتبة aiojobs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiojobs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOJOBS_FUNCS = {
    "يوجوبس_إنشاء_ستشيدولير": "aiojobs.create_scheduler",
    "يوجوبس_يوهتب_اتوميك": "aiojobs.aiohttp.atomic",
    "يوجوبس_يوهتب_جلب_ستشيدولير": "aiojobs.aiohttp.get_scheduler",
    "يوجوبس_يوهتب_جلب_ستشيدولير_فروم_اب": "aiojobs.aiohttp.get_scheduler_from_app",
    "يوجوبس_يوهتب_جلب_ستشيدولير_فروم_ريكويست": "aiojobs.aiohttp.get_scheduler_from_request",
    "يوجوبس_يوهتب_سباون": "aiojobs.aiohttp.spawn",
    "يوجوبس_يوهتب_سيتوب": "aiojobs.aiohttp.setup",
    "يوجوبس_يوهتب_شيلد": "aiojobs.aiohttp.shield",
}

AIOJOBS_CONSTS = {
}

IMPORT_MODULES = ['aiojobs', 'aiojobs.aiohttp']
IMPORT_CHECK = r"(?<![\w.])(?:aiojobs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOJOBS_HELP = [
    "# aiojobs - مكتبة aiojobs للغة APL",
]

_AIOJOBS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiojobs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOJOBS_CONSTS:
        return AIOJOBS_CONSTS[word]
    if word in AIOJOBS_FUNCS:
        return AIOJOBS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOJOBS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOJOBS_TOKEN.sub(_aiojobs_replace, text)
