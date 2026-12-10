"""مولّد تلقائياً — مكتبة librt لـ APL.

مكتبة librt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية librt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBRT_FUNCS = {
    "ليبرت_أساس_64_ب_64_ديكود": "librt.base64.b64decode",
    "ليبرت_أساس_64_ب_64_ينكود": "librt.base64.b64encode",
    "ليبرت_أساس_64_ورلساف_ب_64_ديكود": "librt.base64.urlsafe_b64decode",
    "ليبرت_أساس_64_ورلساف_ب_64_ينكود": "librt.base64.urlsafe_b64encode",
    "ليبرت_سترينجس_اقرأ_ف_32_بي": "librt.strings.read_f32_be",
    "ليبرت_سترينجس_اقرأ_ف_32_لي": "librt.strings.read_f32_le",
    "ليبرت_سترينجس_اقرأ_ف_64_بي": "librt.strings.read_f64_be",
    "ليبرت_سترينجس_اقرأ_ف_64_لي": "librt.strings.read_f64_le",
    "ليبرت_سترينجس_اقرأ_و_16_بي": "librt.strings.read_u16_be",
    "ليبرت_سترينجس_اقرأ_و_16_لي": "librt.strings.read_u16_le",
    "ليبرت_سترينجس_اقرأ_و_32_بي": "librt.strings.read_u32_be",
    "ليبرت_سترينجس_اقرأ_و_32_لي": "librt.strings.read_u32_le",
    "ليبرت_سترينجس_اقرأ_و_64_بي": "librt.strings.read_u64_be",
    "ليبرت_سترينجس_اقرأ_و_64_لي": "librt.strings.read_u64_le",
    "ليبرت_سترينجس_اقرأ_ي_16_بي": "librt.strings.read_i16_be",
    "ليبرت_سترينجس_اقرأ_ي_16_لي": "librt.strings.read_i16_le",
    "ليبرت_سترينجس_اقرأ_ي_32_بي": "librt.strings.read_i32_be",
    "ليبرت_سترينجس_اقرأ_ي_32_لي": "librt.strings.read_i32_le",
    "ليبرت_سترينجس_اقرأ_ي_64_بي": "librt.strings.read_i64_be",
    "ليبرت_سترينجس_اقرأ_ي_64_لي": "librt.strings.read_i64_le",
    "ليبرت_سترينجس_اقرأ_ي_8": "librt.strings.read_i8",
    "ليبرت_سترينجس_اكتب_ف_32_بي": "librt.strings.write_f32_be",
    "ليبرت_سترينجس_اكتب_ف_32_لي": "librt.strings.write_f32_le",
    "ليبرت_سترينجس_اكتب_ف_64_بي": "librt.strings.write_f64_be",
    "ليبرت_سترينجس_اكتب_ف_64_لي": "librt.strings.write_f64_le",
    "ليبرت_سترينجس_اكتب_و_16_بي": "librt.strings.write_u16_be",
    "ليبرت_سترينجس_اكتب_و_16_لي": "librt.strings.write_u16_le",
    "ليبرت_سترينجس_اكتب_و_32_بي": "librt.strings.write_u32_be",
    "ليبرت_سترينجس_اكتب_و_32_لي": "librt.strings.write_u32_le",
    "ليبرت_سترينجس_اكتب_و_64_بي": "librt.strings.write_u64_be",
    "ليبرت_سترينجس_اكتب_و_64_لي": "librt.strings.write_u64_le",
    "ليبرت_سترينجس_اكتب_ي_16_بي": "librt.strings.write_i16_be",
    "ليبرت_سترينجس_اكتب_ي_16_لي": "librt.strings.write_i16_le",
    "ليبرت_سترينجس_اكتب_ي_32_بي": "librt.strings.write_i32_be",
    "ليبرت_سترينجس_اكتب_ي_32_لي": "librt.strings.write_i32_le",
    "ليبرت_سترينجس_اكتب_ي_64_بي": "librt.strings.write_i64_be",
    "ليبرت_سترينجس_اكتب_ي_64_لي": "librt.strings.write_i64_le",
    "ليبرت_سترينجس_اكتب_ي_8": "librt.strings.write_i8",
    "ليبرت_سترينجس_تاوبير": "librt.strings.toupper",
    "ليبرت_سترينجس_تولوير": "librt.strings.tolower",
    "ليبرت_سترينجس_يسالفا": "librt.strings.isalpha",
    "ليبرت_سترينجس_يسالنوم": "librt.strings.isalnum",
    "ليبرت_سترينجس_يسباك": "librt.strings.isspace",
    "ليبرت_سترينجس_يسديجيت": "librt.strings.isdigit",
    "ليبرت_سترينجس_يسيدينتيفير": "librt.strings.isidentifier",
    "ليبرت_عشوائي_راندرانج": "librt.random.randrange",
    "ليبرت_عشوائي_راندينت": "librt.random.randint",
    "ليبرت_عشوائي_سيد": "librt.random.seed",
    "ليبرت_عشوائي_عشوائي": "librt.random.random",
    "ليبرت_فيكس_ألحق": "librt.vecs.append",
    "ليبرت_فيكس_احذف": "librt.vecs.remove",
    "ليبرت_فيكس_اسحب": "librt.vecs.pop",
    "ليبرت_فيكس_مدّد": "librt.vecs.extend",
    "ليبرت_وقت_وقت": "librt.time.time",
    "ليبرت_ينتيرنال_اقرأ_بايتات": "librt.internal.read_bytes",
    "ليبرت_ينتيرنال_اقرأ_تاج": "librt.internal.read_tag",
    "ليبرت_ينتيرنال_اقرأ_صحيح": "librt.internal.read_int",
    "ليبرت_ينتيرنال_اقرأ_عشري": "librt.internal.read_float",
    "ليبرت_ينتيرنال_اقرأ_منطقي": "librt.internal.read_bool",
    "ليبرت_ينتيرنال_اقرأ_نص": "librt.internal.read_str",
    "ليبرت_ينتيرنال_اكتب_بايتات": "librt.internal.write_bytes",
    "ليبرت_ينتيرنال_اكتب_تاج": "librt.internal.write_tag",
    "ليبرت_ينتيرنال_اكتب_صحيح": "librt.internal.write_int",
    "ليبرت_ينتيرنال_اكتب_عشري": "librt.internal.write_float",
    "ليبرت_ينتيرنال_اكتب_منطقي": "librt.internal.write_bool",
    "ليبرت_ينتيرنال_اكتب_نص": "librt.internal.write_str",
    "ليبرت_ينتيرنال_ذاكرة_مؤقتة_فيرسيون": "librt.internal.cache_version",
    "ليبرت_ينتيرنال_يكستراكت_سيمبول": "librt.internal.extract_symbol",
}

LIBRT_CONSTS = {
}

IMPORT_MODULES = ['librt', 'librt.base64', 'librt.internal', 'librt.random', 'librt.strings', 'librt.time', 'librt.vecs']
IMPORT_CHECK = r"(?<![\w.])(?:librt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBRT_HELP = [
    "# librt - مكتبة librt للغة APL",
]

_LIBRT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _librt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBRT_CONSTS:
        return LIBRT_CONSTS[word]
    if word in LIBRT_FUNCS:
        return LIBRT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBRT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBRT_TOKEN.sub(_librt_replace, text)
