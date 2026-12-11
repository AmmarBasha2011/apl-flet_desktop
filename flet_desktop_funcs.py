"""مولّد تلقائياً — مكتبة flet_desktop لـ APL.

مكتبة flet_desktop للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flet_desktop، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLET_DESKTOP_FUNCS = {
    "فليت_ديسكتوب_أغلق_فليت_عرض": "flet_desktop.close_flet_view",
    "فليت_ديسكتوب_افتح_فليت_عرض": "flet_desktop.open_flet_view",
    "فليت_ديسكتوب_افتح_فليت_عرض_اسينك": "flet_desktop.open_flet_view_async",
    "فليت_ديسكتوب_جد_ماكوس_اب_بوندل": "flet_desktop.find_macos_app_bundle",
    "فليت_ديسكتوب_جلب_ارتيفاكت_فيلينام": "flet_desktop.get_artifact_filename",
    "فليت_ديسكتوب_جلب_باكاج_بين_دير": "flet_desktop.get_package_bin_dir",
    "فليت_ديسكتوب_يكسبلين_كلينت_يكسيت": "flet_desktop.explain_client_exit",
    "فليت_ديسكتوب_يكستينسيونس_جد_ميسينج_يكستينسيونس": "flet_desktop.extensions.find_missing_extensions",
    "فليت_ديسكتوب_يكستينسيونس_جد_يكستينسيون_باكاجيس": "flet_desktop.extensions.find_extension_packages",
    "فليت_ديسكتوب_يكستينسيونس_جد_يمبورتيد_مودوليس": "flet_desktop.extensions.find_imported_modules",
    "فليت_ديسكتوب_يكستينسيونس_جد_ينستاليد_يكستينسيونس": "flet_desktop.extensions.find_installed_extensions",
    "فليت_ديسكتوب_يكستينسيونس_جلب_كلينت_يكستينسيونس": "flet_desktop.extensions.get_client_extensions",
    "فليت_ديسكتوب_يكستينسيونس_ينستاليد_يكستينسيون": "flet_desktop.extensions.InstalledExtension",
    "فليت_ديسكتوب_ينسور_كلينت_مخزّن": "flet_desktop.ensure_client_cached",
}

FLET_DESKTOP_CONSTS = {
}

IMPORT_MODULES = ['flet_desktop', 'flet_desktop.extensions']
IMPORT_CHECK = r"(?<![\w.])(?:flet_desktop)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLET_DESKTOP_HELP = [
    "# flet_desktop - مكتبة flet_desktop للغة APL",
]

_FLET_DESKTOP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flet_desktop_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLET_DESKTOP_CONSTS:
        return FLET_DESKTOP_CONSTS[word]
    if word in FLET_DESKTOP_FUNCS:
        return FLET_DESKTOP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLET_DESKTOP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLET_DESKTOP_TOKEN.sub(_flet_desktop_replace, text)
