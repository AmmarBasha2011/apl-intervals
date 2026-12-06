"""مولّد تلقائياً — مكتبة intervals لـ APL.

مكتبة intervals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية intervals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTERVALS_FUNCS = {
    "ينتيرفالس_بارسير_ينتيرفال_بارسير": "intervals.parser.IntervalParser",
    "ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_تسلسل": "intervals.parser.IntervalParser.parse_sequence",
    "ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_سينجل_قيمة": "intervals.parser.IntervalParser.parse_single_value",
    "ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_وبجيكت": "intervals.parser.IntervalParser.parse_object",
    "ينتيرفالس_بارسير_ينتيرفال_نص_بارسير": "intervals.parser.IntervalStringParser",
    "ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_باونديد_مدى": "intervals.parser.IntervalStringParser.parse_bounded_range",
    "ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_نص": "intervals.parser.IntervalStringParser.parse_string",
    "ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_هيفين_مدى": "intervals.parser.IntervalStringParser.parse_hyphen_range",
    "ينتيرفالس_يكسك_قيمة_كويرسيون_استثناء": "intervals.exc.ValueCoercionException",
    "ينتيرفالس_يكسك_مدى_باوندس_استثناء": "intervals.exc.RangeBoundsException",
    "ينتيرفالس_يكسك_يليجال_ارجومينت": "intervals.exc.IllegalArgument",
    "ينتيرفالس_يكسك_ينتيرفال_استثناء": "intervals.exc.IntervalException",
    "ينتيرفالس_ينتيرفال_بي_2_راوند": "intervals.interval.py2round",
    "ينتيرفالس_ينتيرفال_تاريخ_وقت_ينتيرفال": "intervals.interval.DateTimeInterval",
    "ينتيرفالس_ينتيرفال_تاريخ_ينتيرفال": "intervals.interval.DateInterval",
    "ينتيرفالس_ينتيرفال_تشاراكتير_ينتيرفال": "intervals.interval.CharacterInterval",
    "ينتيرفالس_ينتيرفال_تشاراكتير_ينتيرفال_كويرك_وبج": "intervals.interval.CharacterInterval.coerce_obj",
    "ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال": "intervals.interval.DecimalInterval",
    "ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال_راوند_قيمة_حسب_ستيب": "intervals.interval.DecimalInterval.round_value_by_step",
    "ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال_كويرك_نص": "intervals.interval.DecimalInterval.coerce_string",
    "ينتيرفالس_ينتيرفال_رقم_ينتيرفال": "intervals.interval.NumberInterval",
    "ينتيرفالس_ينتيرفال_رقم_ينتيرفال_راوند_قيمة_حسب_ستيب": "intervals.interval.NumberInterval.round_value_by_step",
    "ينتيرفالس_ينتيرفال_صحيح_ينتيرفال": "intervals.interval.IntInterval",
    "ينتيرفالس_ينتيرفال_صحيح_ينتيرفال_كويرك_وبج": "intervals.interval.IntInterval.coerce_obj",
    "ينتيرفالس_ينتيرفال_عشري_ينتيرفال": "intervals.interval.FloatInterval",
    "ينتيرفالس_ينتيرفال_كانونيكاليز": "intervals.interval.canonicalize",
    "ينتيرفالس_ينتيرفال_كانونيكاليز_لوير": "intervals.interval.canonicalize_lower",
    "ينتيرفالس_ينتيرفال_كانونيكاليز_وبير": "intervals.interval.canonicalize_upper",
    "ينتيرفالس_ينتيرفال_كويرك_ينتيرفال": "intervals.interval.coerce_interval",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال": "intervals.interval.AbstractInterval",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_افتح": "intervals.interval.AbstractInterval.open",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_افتح_كلوسيد": "intervals.interval.AbstractInterval.open_closed",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_انسخ_ارجس": "intervals.interval.AbstractInterval.copy_args",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_جريتير_ثان": "intervals.interval.AbstractInterval.greater_than",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_جلب": "intervals.interval.AbstractInterval.glb",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_راوند_قيمة_حسب_ستيب": "intervals.interval.AbstractInterval.round_value_by_step",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_سوب": "intervals.interval.AbstractInterval.sup",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_عند_ليست": "intervals.interval.AbstractInterval.at_least",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_عند_موست": "intervals.interval.AbstractInterval.at_most",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_فروم_نص": "intervals.interval.AbstractInterval.from_string",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كل": "intervals.interval.AbstractInterval.all",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كلوسيد": "intervals.interval.AbstractInterval.closed",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كلوسيد_افتح": "intervals.interval.AbstractInterval.closed_open",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_قيمة": "intervals.interval.AbstractInterval.coerce_value",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_نص": "intervals.interval.AbstractInterval.coerce_string",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_وبج": "intervals.interval.AbstractInterval.coerce_obj",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_لوب": "intervals.interval.AbstractInterval.lub",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_ليس_ثان": "intervals.interval.AbstractInterval.less_than",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_هل_كونيكتيد": "intervals.interval.AbstractInterval.is_connected",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_يكوالس": "intervals.interval.AbstractInterval.equals",
    "ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_ينف": "intervals.interval.AbstractInterval.inf",
    "ينتيرفالس_ينتيرفال_هل_رقم": "intervals.interval.is_number",
    "ينتيرفالس_ينتيرفال_ينتيرفال_فاكتوري": "intervals.interval.IntervalFactory",
    "ينتيرفالس_ينتيرفال_ينتيرفال_فاكتوري_فروم_نص": "intervals.interval.IntervalFactory.from_string",
}

INTERVALS_CONSTS = {
}

IMPORT_MODULES = ['intervals', 'intervals.exc', 'intervals.interval', 'intervals.parser']
IMPORT_CHECK = r"(?<![\w.])(?:intervals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTERVALS_HELP = [
    "# intervals - مكتبة intervals للغة APL",
]

_INTERVALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _intervals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTERVALS_CONSTS:
        return INTERVALS_CONSTS[word]
    if word in INTERVALS_FUNCS:
        return INTERVALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTERVALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTERVALS_TOKEN.sub(_intervals_replace, text)
