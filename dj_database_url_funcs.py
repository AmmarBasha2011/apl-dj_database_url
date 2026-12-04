"""مولّد تلقائياً — مكتبة dj_database_url لـ APL.

مكتبة dj_database_url للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dj_database_url، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_DATABASE_URL_FUNCS = {
    "دج_داتاباس_ورل_DB_إعداد": "dj_database_url.DBConfig",
    "دج_داتاباس_ورل_إعداد": "dj_database_url.config",
    "دج_داتاباس_ورل_ابلي_سل_كا": "dj_database_url.apply_ssl_ca",
    "دج_داتاباس_ورل_ابلي_كورينت_ستشيما": "dj_database_url.apply_current_schema",
    "دج_داتاباس_ورل_افتراضي_إلى_ين_ميموري_دب": "dj_database_url.default_to_in_memory_db",
    "دج_داتاباس_ورل_افتراضي_بوستبروسيس": "dj_database_url.default_postprocess",
    "دج_داتاباس_ورل_بارس": "dj_database_url.parse",
    "دج_داتاباس_ورل_بارس_خطأ": "dj_database_url.ParseError",
    "دج_داتاباس_ورل_ريجيستير": "dj_database_url.register",
    "دج_داتاباس_ورل_سترينجيفي_بورت": "dj_database_url.stringify_port",
    "دج_داتاباس_ورل_ونكنون_ستشيم_خطأ": "dj_database_url.UnknownSchemeError",
    "دج_داتاباس_ورل_ينجين": "dj_database_url.Engine",
}

DJ_DATABASE_URL_CONSTS = {
    "دج_داتاباس_ورل_افتراضي_ENV": "dj_database_url.DEFAULT_ENV",
}

IMPORT_MODULES = ['dj_database_url']
IMPORT_CHECK = r"(?<![\w.])(?:dj_database_url)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_DATABASE_URL_HELP = [
    "# dj_database_url - مكتبة dj_database_url للغة APL",
]

_DJ_DATABASE_URL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_database_url_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_DATABASE_URL_CONSTS:
        return DJ_DATABASE_URL_CONSTS[word]
    if word in DJ_DATABASE_URL_FUNCS:
        return DJ_DATABASE_URL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_DATABASE_URL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_DATABASE_URL_TOKEN.sub(_dj_database_url_replace, text)
