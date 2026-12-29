Last updated: 2026-12-06

# مكتبة intervals للغة APL

مكتبة intervals للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `intervals`.

## التثبيت

```
عمار مكتبة تحميل intervals
```

أو من داخل مشروعك:

```apl
استورد intervals
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `intervals`، فلازم تكون متسطبة:

```
pip install intervals
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتيرفالس_بارسير_ينتيرفال_بارسير` | `intervals.parser.IntervalParser` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_تسلسل` | `intervals.parser.IntervalParser.parse_sequence` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_سينجل_قيمة` | `intervals.parser.IntervalParser.parse_single_value` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_بارسير_بارس_وبجيكت` | `intervals.parser.IntervalParser.parse_object` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_نص_بارسير` | `intervals.parser.IntervalStringParser` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_باونديد_مدى` | `intervals.parser.IntervalStringParser.parse_bounded_range` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_نص` | `intervals.parser.IntervalStringParser.parse_string` | دالة |
| `ينتيرفالس_بارسير_ينتيرفال_نص_بارسير_بارس_هيفين_مدى` | `intervals.parser.IntervalStringParser.parse_hyphen_range` | دالة |
| `ينتيرفالس_يكسك_قيمة_كويرسيون_استثناء` | `intervals.exc.ValueCoercionException` | دالة |
| `ينتيرفالس_يكسك_مدى_باوندس_استثناء` | `intervals.exc.RangeBoundsException` | دالة |
| `ينتيرفالس_يكسك_يليجال_ارجومينت` | `intervals.exc.IllegalArgument` | دالة |
| `ينتيرفالس_يكسك_ينتيرفال_استثناء` | `intervals.exc.IntervalException` | دالة |
| `ينتيرفالس_ينتيرفال_بي_2_راوند` | `intervals.interval.py2round` | دالة |
| `ينتيرفالس_ينتيرفال_تاريخ_وقت_ينتيرفال` | `intervals.interval.DateTimeInterval` | دالة |
| `ينتيرفالس_ينتيرفال_تاريخ_ينتيرفال` | `intervals.interval.DateInterval` | دالة |
| `ينتيرفالس_ينتيرفال_تشاراكتير_ينتيرفال` | `intervals.interval.CharacterInterval` | دالة |
| `ينتيرفالس_ينتيرفال_تشاراكتير_ينتيرفال_كويرك_وبج` | `intervals.interval.CharacterInterval.coerce_obj` | دالة |
| `ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال` | `intervals.interval.DecimalInterval` | دالة |
| `ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال_راوند_قيمة_حسب_ستيب` | `intervals.interval.DecimalInterval.round_value_by_step` | دالة |
| `ينتيرفالس_ينتيرفال_ديسيمال_ينتيرفال_كويرك_نص` | `intervals.interval.DecimalInterval.coerce_string` | دالة |
| `ينتيرفالس_ينتيرفال_رقم_ينتيرفال` | `intervals.interval.NumberInterval` | دالة |
| `ينتيرفالس_ينتيرفال_رقم_ينتيرفال_راوند_قيمة_حسب_ستيب` | `intervals.interval.NumberInterval.round_value_by_step` | دالة |
| `ينتيرفالس_ينتيرفال_صحيح_ينتيرفال` | `intervals.interval.IntInterval` | دالة |
| `ينتيرفالس_ينتيرفال_صحيح_ينتيرفال_كويرك_وبج` | `intervals.interval.IntInterval.coerce_obj` | دالة |
| `ينتيرفالس_ينتيرفال_عشري_ينتيرفال` | `intervals.interval.FloatInterval` | دالة |
| `ينتيرفالس_ينتيرفال_كانونيكاليز` | `intervals.interval.canonicalize` | دالة |
| `ينتيرفالس_ينتيرفال_كانونيكاليز_لوير` | `intervals.interval.canonicalize_lower` | دالة |
| `ينتيرفالس_ينتيرفال_كانونيكاليز_وبير` | `intervals.interval.canonicalize_upper` | دالة |
| `ينتيرفالس_ينتيرفال_كويرك_ينتيرفال` | `intervals.interval.coerce_interval` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال` | `intervals.interval.AbstractInterval` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_افتح` | `intervals.interval.AbstractInterval.open` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_افتح_كلوسيد` | `intervals.interval.AbstractInterval.open_closed` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_انسخ_ارجس` | `intervals.interval.AbstractInterval.copy_args` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_جريتير_ثان` | `intervals.interval.AbstractInterval.greater_than` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_جلب` | `intervals.interval.AbstractInterval.glb` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_راوند_قيمة_حسب_ستيب` | `intervals.interval.AbstractInterval.round_value_by_step` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_سوب` | `intervals.interval.AbstractInterval.sup` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_عند_ليست` | `intervals.interval.AbstractInterval.at_least` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_عند_موست` | `intervals.interval.AbstractInterval.at_most` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_فروم_نص` | `intervals.interval.AbstractInterval.from_string` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كل` | `intervals.interval.AbstractInterval.all` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كلوسيد` | `intervals.interval.AbstractInterval.closed` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كلوسيد_افتح` | `intervals.interval.AbstractInterval.closed_open` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_قيمة` | `intervals.interval.AbstractInterval.coerce_value` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_نص` | `intervals.interval.AbstractInterval.coerce_string` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_كويرك_وبج` | `intervals.interval.AbstractInterval.coerce_obj` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_لوب` | `intervals.interval.AbstractInterval.lub` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_ليس_ثان` | `intervals.interval.AbstractInterval.less_than` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_هل_كونيكتيد` | `intervals.interval.AbstractInterval.is_connected` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_يكوالس` | `intervals.interval.AbstractInterval.equals` | دالة |
| `ينتيرفالس_ينتيرفال_مجرد_ينتيرفال_ينف` | `intervals.interval.AbstractInterval.inf` | دالة |
| `ينتيرفالس_ينتيرفال_هل_رقم` | `intervals.interval.is_number` | دالة |
| `ينتيرفالس_ينتيرفال_ينتيرفال_فاكتوري` | `intervals.interval.IntervalFactory` | دالة |
| `ينتيرفالس_ينتيرفال_ينتيرفال_فاكتوري_فروم_نص` | `intervals.interval.IntervalFactory.from_string` | دالة |
