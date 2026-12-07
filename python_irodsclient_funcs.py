"""مولّد تلقائياً — مكتبة python_irodsclient لـ APL.

مكتبة build للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية build، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_IRODSCLIENT_FUNCS = {
    "بويلد_وتيل_بروجيكت_وهيل_ميتاداتا": "build.util.project_wheel_metadata",
    "بويلد_ينف_افتراضي_يسولاتيد_ينف": "build.env.DefaultIsolatedEnv",
    "بويلد_ينف_افتراضي_يسولاتيد_ينف_ماك_يكسترا_ينفيرون": "build.env.DefaultIsolatedEnv.make_extra_environ",
    "بويلد_ينف_افتراضي_يسولاتيد_ينف_ينستال": "build.env.DefaultIsolatedEnv.install",
    "بويلد_ينف_افتراضي_يسولاتيد_ينف_ينستاليد_فيرسيونس": "build.env.DefaultIsolatedEnv.installed_versions",
    "بويلد_ينف_يسولاتيد_ينف": "build.env.IsolatedEnv",
    "بويلد_ينف_يسولاتيد_ينف_ماك_يكسترا_ينفيرون": "build.env.IsolatedEnv.make_extra_environ",
}

PYTHON_IRODSCLIENT_CONSTS = {
    "بويلد_وتيل_TYPE_تشيكينج": "build.util.TYPE_CHECKING",
    "بويلد_ينف_TYPE_تشيكينج": "build.env.TYPE_CHECKING",
}

IMPORT_MODULES = ['build', 'build.env', 'build.util']
IMPORT_CHECK = r"(?<![\w.])(?:build)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_IRODSCLIENT_HELP = [
    "# python_irodsclient - مكتبة build للغة APL",
]

_PYTHON_IRODSCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_irodsclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_IRODSCLIENT_CONSTS:
        return PYTHON_IRODSCLIENT_CONSTS[word]
    if word in PYTHON_IRODSCLIENT_FUNCS:
        return PYTHON_IRODSCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_IRODSCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_IRODSCLIENT_TOKEN.sub(_python_irodsclient_replace, text)
