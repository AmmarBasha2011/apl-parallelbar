"""مولّد تلقائياً — مكتبة parallelbar لـ APL.

مكتبة parallelbar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية parallelbar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PARALLELBAR_FUNCS = {
    "باراليلبار_باراليلبار_بروجريس_بار": "parallelbar.parallelbar.ProgressBar",
    "باراليلبار_باراليلبار_بروجريس_بار_أغلق": "parallelbar.parallelbar.ProgressBar.close",
    "باراليلبار_باراليلبار_بروجريس_ستارماب": "parallelbar.parallelbar.progress_starmap",
    "باراليلبار_باراليلبار_بروجريس_طبّق": "parallelbar.parallelbar.progress_map",
    "باراليلبار_باراليلبار_بروجريس_يماب": "parallelbar.parallelbar.progress_imap",
    "باراليلبار_باراليلبار_بروجريس_يمابو": "parallelbar.parallelbar.progress_imapu",
    "باراليلبار_تولس_جلب_باكس_عدد": "parallelbar.tools.get_packs_count",
    "باراليلبار_تولس_جلب_طول": "parallelbar.tools.get_len",
    "باراليلبار_تولس_فونك_ارجس_ونباك": "parallelbar.tools.func_args_unpack",
    "باراليلبار_تولس_فيبوناكسي": "parallelbar.tools.fibonacci",
    "باراليلبار_تولس_كبو_بينتش": "parallelbar.tools.cpu_bench",
    "باراليلبار_تولس_كرر_حسب_باك": "parallelbar.tools.iterate_by_pack",
    "باراليلبار_ورابيرس_أضف_بروجريس": "parallelbar.wrappers.add_progress",
    "باراليلبار_ورابيرس_إيقاف_فونكتيون": "parallelbar.wrappers.stop_function",
    "باراليلبار_ورابيرس_بروجريس_ستاتوس": "parallelbar.wrappers.ProgressStatus",
    "باراليلبار_ورابيرس_ستوبيت_بعد_مهلة": "parallelbar.wrappers.stopit_after_timeout",
    "باراليلبار_ورابيرس_ينيت_وركير": "parallelbar.wrappers.init_worker",
}

PARALLELBAR_CONSTS = {
}

IMPORT_MODULES = ['parallelbar', 'parallelbar.parallelbar', 'parallelbar.tools', 'parallelbar.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:parallelbar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PARALLELBAR_HELP = [
    "# parallelbar - مكتبة parallelbar للغة APL",
]

_PARALLELBAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _parallelbar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PARALLELBAR_CONSTS:
        return PARALLELBAR_CONSTS[word]
    if word in PARALLELBAR_FUNCS:
        return PARALLELBAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PARALLELBAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PARALLELBAR_TOKEN.sub(_parallelbar_replace, text)
