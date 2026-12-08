"""مولّد تلقائياً — مكتبة pylib_free لـ APL.

مكتبة pylib_free للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylib_free، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLIB_FREE_FUNCS = {
    "بيليب_فري_كور_آخر": "pylib_free.core.last",
    "بيليب_فري_كور_أضف_أيام": "pylib_free.core.add_days",
    "بيليب_فري_كور_أول": "pylib_free.core.first",
    "بيليب_فري_كور_اربط": "pylib_free.core.join",
    "بيليب_فري_كور_امسح": "pylib_free.core.clear",
    "بيليب_فري_كور_انتظار": "pylib_free.core.wait",
    "بيليب_فري_كور_بيرموت": "pylib_free.core.permute",
    "بيليب_فري_كور_تشويك": "pylib_free.core.choice",
    "بيليب_فري_كور_تودي": "pylib_free.core.today",
    "بيليب_فري_كور_تيميستامب": "pylib_free.core.timestamp",
    "بيليب_فري_كور_جسون_حمّل": "pylib_free.core.json_load",
    "بيليب_فري_كور_جسون_دومبس": "pylib_free.core.json_dumps",
    "بيليب_فري_كور_جسون_فرّغ": "pylib_free.core.json_dump",
    "بيليب_فري_كور_جسون_لودس": "pylib_free.core.json_loads",
    "بيليب_فري_كور_جلب_ساف": "pylib_free.core.get_safe",
    "بيليب_فري_كور_راندفلوت": "pylib_free.core.randfloat",
    "بيليب_فري_كور_راندنوم": "pylib_free.core.randnum",
    "بيليب_فري_كور_ريبلاك": "pylib_free.core.replace",
    "بيليب_فري_كور_ريجيكس_سوب": "pylib_free.core.regex_sub",
    "بيليب_فري_كور_ريجيكس_سيرتش": "pylib_free.core.regex_search",
    "بيليب_فري_كور_ريجيكس_طابق": "pylib_free.core.regex_match",
    "بيليب_فري_كور_ريجيكس_فيندال": "pylib_free.core.regex_findall",
    "بيليب_فري_كور_ستريب": "pylib_free.core.strip",
    "بيليب_فري_كور_ستوبواتش": "pylib_free.core.stopwatch",
    "بيليب_فري_كور_سطّح": "pylib_free.core.flatten",
    "بيليب_فري_كور_سقرت": "pylib_free.core.sqrt",
    "بيليب_فري_كور_سيل": "pylib_free.core.ceil",
    "بيليب_فري_كور_شوفل_قائمة": "pylib_free.core.shuffle_list",
    "بيليب_فري_كور_عدد_يليمينتس": "pylib_free.core.count_elements",
    "بيليب_فري_كور_فاكتوريال": "pylib_free.core.factorial",
    "بيليب_فري_كور_فريد": "pylib_free.core.unique",
    "بيليب_فري_كور_فلور": "pylib_free.core.floor",
    "بيليب_فري_كور_قائمة_طول": "pylib_free.core.list_len",
    "بيليب_فري_كور_قاموس_عناصر": "pylib_free.core.dict_items",
    "بيليب_فري_كور_قاموس_قيم": "pylib_free.core.dict_values",
    "بيليب_فري_كور_قاموس_مفاتيح": "pylib_free.core.dict_keys",
    "بيليب_فري_كور_قسّم": "pylib_free.core.split",
    "بيليب_فري_كور_كروس_ضرب": "pylib_free.core.cross_product",
    "بيليب_فري_كور_كورينت_مسار": "pylib_free.core.current_path",
    "بيليب_فري_كور_كومبين": "pylib_free.core.combine",
    "بيليب_فري_كور_كوينفليب": "pylib_free.core.coinflip",
    "بيليب_فري_كور_لوكالتيم": "pylib_free.core.localtime",
    "بيليب_فري_كور_لويركاس": "pylib_free.core.lowercase",
    "بيليب_فري_كور_ليستدير": "pylib_free.core.listdir",
    "بيليب_فري_كور_ماك_دير": "pylib_free.core.make_dir",
    "بيليب_فري_كور_ملف_يكسيستس": "pylib_free.core.file_exists",
    "بيليب_فري_كور_ميرج_ديكتس": "pylib_free.core.merge_dicts",
    "بيليب_فري_كور_نو": "pylib_free.core.now",
    "بيليب_فري_كور_نوم_ونتيل": "pylib_free.core.sleep_until",
    "بيليب_فري_كور_هل_رقم": "pylib_free.core.is_number",
    "بيليب_فري_كور_وبيركاس": "pylib_free.core.uppercase",
    "بيليب_فري_كور_يكسيت_بروجرام": "pylib_free.core.exit_program",
    "بيليب_فري_كور_يندليس_دورة": "pylib_free.core.endless_cycle",
}

PYLIB_FREE_CONSTS = {
}

IMPORT_MODULES = ['pylib_free', 'pylib_free.core']
IMPORT_CHECK = r"(?<![\w.])(?:pylib_free)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLIB_FREE_HELP = [
    "# pylib_free - مكتبة pylib_free للغة APL",
]

_PYLIB_FREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylib_free_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLIB_FREE_CONSTS:
        return PYLIB_FREE_CONSTS[word]
    if word in PYLIB_FREE_FUNCS:
        return PYLIB_FREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLIB_FREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLIB_FREE_TOKEN.sub(_pylib_free_replace, text)
