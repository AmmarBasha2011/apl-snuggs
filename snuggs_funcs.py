"""مولّد تلقائياً — مكتبة snuggs لـ APL.

مكتبة snuggs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snuggs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNUGGS_FUNCS = {
    "سنوجس_اساري": "snuggs.asarray",
    "سنوجس_بروسيس_ارج": "snuggs.processArg",
    "سنوجس_بروسيس_قائمة": "snuggs.processList",
    "سنوجس_ريسولف_فار": "snuggs.resolve_var",
    "سنوجس_ريسولف_فونك": "snuggs.resolve_func",
    "سنوجس_كتكس": "snuggs.ctx",
    "سنوجس_كونتيكست": "snuggs.Context",
    "سنوجس_كونتيكست_أضف": "snuggs.Context.add",
    "سنوجس_كونتيكست_امسح": "snuggs.Context.clear",
    "سنوجس_كونتيكست_جلب": "snuggs.Context.get",
    "سنوجس_كونتيكست_لوكوب": "snuggs.Context.lookup",
    "سنوجس_هاندل_سطر": "snuggs.handleLine",
    "سنوجس_يفال": "snuggs.eval",
    "سنوجس_يكسبريسيون_خطأ": "snuggs.ExpressionError",
}

SNUGGS_CONSTS = {
}

IMPORT_MODULES = ['snuggs']
IMPORT_CHECK = r"(?<![\w.])(?:snuggs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNUGGS_HELP = [
    "# snuggs - مكتبة snuggs للغة APL",
]

_SNUGGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snuggs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNUGGS_CONSTS:
        return SNUGGS_CONSTS[word]
    if word in SNUGGS_FUNCS:
        return SNUGGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNUGGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNUGGS_TOKEN.sub(_snuggs_replace, text)
