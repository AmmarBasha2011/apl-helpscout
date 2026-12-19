"""مولّد تلقائياً — مكتبة helpscout لـ APL.

مكتبة helpscout للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية helpscout، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HELPSCOUT_FUNCS = {
    "هيلب_سكاوت_كلينت_هيلب_سكاوت": "helpscout.client.HelpScout",
    "هيلب_سكاوت_كلينت_هيلب_سكاوت_جلب_وبجيكتس": "helpscout.client.HelpScout.get_objects",
    "هيلب_سكاوت_كلينت_هيلب_سكاوت_هيت": "helpscout.client.HelpScout.hit",
    "هيلب_سكاوت_كلينت_هيلب_سكاوت_هيت_2": "helpscout.client.HelpScout.hit_",
    "هيلب_سكاوت_كلينت_هيلب_سكاوت_يندبوينت_ريكويستير": "helpscout.client.HelpScoutEndpointRequester",
    "هيلب_سكاوت_موديل_جلب_سوبكلاس_ينستانك": "helpscout.model.get_subclass_instance",
    "هيلب_سكاوت_موديل_هيلب_سكاوت_وبجيكت": "helpscout.model.HelpScoutObject",
    "هيلب_سكاوت_موديل_هيلب_سكاوت_وبجيكت_فروم_ريسولتس": "helpscout.model.HelpScoutObject.from_results",
    "هيلب_سكاوت_موديل_هيلب_سكاوت_وبجيكت_كلس": "helpscout.model.HelpScoutObject.cls",
    "هيلب_سكاوت_يكسيبتيونس_هيلب_سكاوت_استثناء": "helpscout.exceptions.HelpScoutException",
    "هيلب_سكاوت_يكسيبتيونس_هيلب_سكاوت_اوثينتيكاتيون_استثناء": "helpscout.exceptions.HelpScoutAuthenticationException",
    "هيلب_سكاوت_يكسيبتيونس_هيلب_سكاوت_معدل_حد_يكسيديد_استثناء": "helpscout.exceptions.HelpScoutRateLimitExceededException",
}

HELPSCOUT_CONSTS = {
}

IMPORT_MODULES = ['helpscout', 'helpscout.client', 'helpscout.exceptions', 'helpscout.model']
IMPORT_CHECK = r"(?<![\w.])(?:helpscout)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HELPSCOUT_HELP = [
    "# helpscout - مكتبة helpscout للغة APL",
]

_HELPSCOUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _helpscout_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HELPSCOUT_CONSTS:
        return HELPSCOUT_CONSTS[word]
    if word in HELPSCOUT_FUNCS:
        return HELPSCOUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HELPSCOUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HELPSCOUT_TOKEN.sub(_helpscout_replace, text)
