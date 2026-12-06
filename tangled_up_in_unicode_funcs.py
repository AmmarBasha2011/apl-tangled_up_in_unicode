"""مولّد تلقائياً — مكتبة tangled_up_in_unicode لـ APL.

مكتبة tangled_up_in_unicode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tangled_up_in_unicode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TANGLED_UP_IN_UNICODE_FUNCS = {
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_اج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.age",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_اج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.age_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_اسم": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.name",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_بروب_قائمة": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.prop_list",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_بلوك": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.block",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_بلوك_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.block_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_بيديريكتيونال": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.bidirectional",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_بيديريكتيونال_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.bidirectional_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_تيتليكاس": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.titlecase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_ديجيت": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.digit",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_ديسيمال": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.decimal",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_ديكومبوسيتيون": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.decomposition",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_سكريبت": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.script",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_سكريبت_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.script_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_كاتيجوري": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.category",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_كاتيجوري_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.category_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_كومبينينج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.combining",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_كومبينينج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.combining_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_لويركاس": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.lowercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_ميروريد": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.mirrored",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_نوميريك": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.numeric",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_وبيركاس": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.uppercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_يست_اسيان_ويدث": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.east_asian_width",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_12_0_1_يست_اسيان_ويدث_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_12_0_1.east_asian_width_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_اج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.age",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_اج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.age_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_اسم": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.name",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_بروب_قائمة": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.prop_list",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_بلوك": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.block",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_بلوك_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.block_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_بيديريكتيونال": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.bidirectional",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_بيديريكتيونال_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.bidirectional_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_تيتليكاس": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.titlecase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_ديجيت": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.digit",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_ديسيمال": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.decimal",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_ديكومبوسيتيون": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.decomposition",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_سكريبت": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.script",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_سكريبت_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.script_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_كاتيجوري": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.category",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_كاتيجوري_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.category_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_كومبينينج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.combining",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_كومبينينج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.combining_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_لويركاس": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.lowercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_ميروريد": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.mirrored",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_نوميريك": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.numeric",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_وبيركاس": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.uppercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_يست_اسيان_ويدث": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.east_asian_width",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_13_0_0_يست_اسيان_ويدث_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_13_0_0.east_asian_width_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_اج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.age",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_اج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.age_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_اسم": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.name",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_بروب_قائمة": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.prop_list",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_بلوك": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.block",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_بلوك_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.block_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_بيديريكتيونال": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.bidirectional",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_بيديريكتيونال_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.bidirectional_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_تيتليكاس": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.titlecase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_ديجيت": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.digit",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_ديسيمال": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.decimal",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_ديكومبوسيتيون": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.decomposition",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_سكريبت": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.script",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_سكريبت_ابر": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.script_abbr",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_كاتيجوري": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.category",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_كاتيجوري_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.category_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_كومبينينج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.combining",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_كومبينينج_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.combining_long",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_لويركاس": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.lowercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_ميروريد": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.mirrored",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_نوميريك": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.numeric",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_وبيركاس": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.uppercase",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_يست_اسيان_ويدث": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.east_asian_width",
    "تانجليد_وب_ين_ونيكود_تانجليد_وب_ين_ونيكود_14_0_0_يست_اسيان_ويدث_لونج": "tangled_up_in_unicode.tangled_up_in_unicode_14_0_0.east_asian_width_long",
}

TANGLED_UP_IN_UNICODE_CONSTS = {
}

IMPORT_MODULES = ['tangled_up_in_unicode', 'tangled_up_in_unicode.tangled_up_in_unicode_12_0_1', 'tangled_up_in_unicode.tangled_up_in_unicode_13_0_0', 'tangled_up_in_unicode.tangled_up_in_unicode_14_0_0']
IMPORT_CHECK = r"(?<![\w.])(?:tangled_up_in_unicode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TANGLED_UP_IN_UNICODE_HELP = [
    "# tangled_up_in_unicode - مكتبة tangled_up_in_unicode للغة APL",
]

_TANGLED_UP_IN_UNICODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tangled_up_in_unicode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TANGLED_UP_IN_UNICODE_CONSTS:
        return TANGLED_UP_IN_UNICODE_CONSTS[word]
    if word in TANGLED_UP_IN_UNICODE_FUNCS:
        return TANGLED_UP_IN_UNICODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TANGLED_UP_IN_UNICODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TANGLED_UP_IN_UNICODE_TOKEN.sub(_tangled_up_in_unicode_replace, text)
