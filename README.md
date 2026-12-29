Last updated: 2026-12-10

# مكتبة librt للغة APL

مكتبة librt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `librt`.

## التثبيت

```
عمار مكتبة تحميل librt
```

أو من داخل مشروعك:

```apl
استورد librt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `librt`، فلازم تكون متسطبة:

```
pip install librt
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 68، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبرت_أساس_64_ب_64_ديكود` | `librt.base64.b64decode` | دالة |
| `ليبرت_أساس_64_ب_64_ينكود` | `librt.base64.b64encode` | دالة |
| `ليبرت_أساس_64_ورلساف_ب_64_ديكود` | `librt.base64.urlsafe_b64decode` | دالة |
| `ليبرت_أساس_64_ورلساف_ب_64_ينكود` | `librt.base64.urlsafe_b64encode` | دالة |
| `ليبرت_سترينجس_اقرأ_ف_32_بي` | `librt.strings.read_f32_be` | دالة |
| `ليبرت_سترينجس_اقرأ_ف_32_لي` | `librt.strings.read_f32_le` | دالة |
| `ليبرت_سترينجس_اقرأ_ف_64_بي` | `librt.strings.read_f64_be` | دالة |
| `ليبرت_سترينجس_اقرأ_ف_64_لي` | `librt.strings.read_f64_le` | دالة |
| `ليبرت_سترينجس_اقرأ_و_16_بي` | `librt.strings.read_u16_be` | دالة |
| `ليبرت_سترينجس_اقرأ_و_16_لي` | `librt.strings.read_u16_le` | دالة |
| `ليبرت_سترينجس_اقرأ_و_32_بي` | `librt.strings.read_u32_be` | دالة |
| `ليبرت_سترينجس_اقرأ_و_32_لي` | `librt.strings.read_u32_le` | دالة |
| `ليبرت_سترينجس_اقرأ_و_64_بي` | `librt.strings.read_u64_be` | دالة |
| `ليبرت_سترينجس_اقرأ_و_64_لي` | `librt.strings.read_u64_le` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_16_بي` | `librt.strings.read_i16_be` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_16_لي` | `librt.strings.read_i16_le` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_32_بي` | `librt.strings.read_i32_be` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_32_لي` | `librt.strings.read_i32_le` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_64_بي` | `librt.strings.read_i64_be` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_64_لي` | `librt.strings.read_i64_le` | دالة |
| `ليبرت_سترينجس_اقرأ_ي_8` | `librt.strings.read_i8` | دالة |
| `ليبرت_سترينجس_اكتب_ف_32_بي` | `librt.strings.write_f32_be` | دالة |
| `ليبرت_سترينجس_اكتب_ف_32_لي` | `librt.strings.write_f32_le` | دالة |
| `ليبرت_سترينجس_اكتب_ف_64_بي` | `librt.strings.write_f64_be` | دالة |
| `ليبرت_سترينجس_اكتب_ف_64_لي` | `librt.strings.write_f64_le` | دالة |
| `ليبرت_سترينجس_اكتب_و_16_بي` | `librt.strings.write_u16_be` | دالة |
| `ليبرت_سترينجس_اكتب_و_16_لي` | `librt.strings.write_u16_le` | دالة |
| `ليبرت_سترينجس_اكتب_و_32_بي` | `librt.strings.write_u32_be` | دالة |
| `ليبرت_سترينجس_اكتب_و_32_لي` | `librt.strings.write_u32_le` | دالة |
| `ليبرت_سترينجس_اكتب_و_64_بي` | `librt.strings.write_u64_be` | دالة |
| `ليبرت_سترينجس_اكتب_و_64_لي` | `librt.strings.write_u64_le` | دالة |
| `ليبرت_سترينجس_اكتب_ي_16_بي` | `librt.strings.write_i16_be` | دالة |
| `ليبرت_سترينجس_اكتب_ي_16_لي` | `librt.strings.write_i16_le` | دالة |
| `ليبرت_سترينجس_اكتب_ي_32_بي` | `librt.strings.write_i32_be` | دالة |
| `ليبرت_سترينجس_اكتب_ي_32_لي` | `librt.strings.write_i32_le` | دالة |
| `ليبرت_سترينجس_اكتب_ي_64_بي` | `librt.strings.write_i64_be` | دالة |
| `ليبرت_سترينجس_اكتب_ي_64_لي` | `librt.strings.write_i64_le` | دالة |
| `ليبرت_سترينجس_اكتب_ي_8` | `librt.strings.write_i8` | دالة |
| `ليبرت_سترينجس_تاوبير` | `librt.strings.toupper` | دالة |
| `ليبرت_سترينجس_تولوير` | `librt.strings.tolower` | دالة |
| `ليبرت_سترينجس_يسالفا` | `librt.strings.isalpha` | دالة |
| `ليبرت_سترينجس_يسالنوم` | `librt.strings.isalnum` | دالة |
| `ليبرت_سترينجس_يسباك` | `librt.strings.isspace` | دالة |
| `ليبرت_سترينجس_يسديجيت` | `librt.strings.isdigit` | دالة |
| `ليبرت_سترينجس_يسيدينتيفير` | `librt.strings.isidentifier` | دالة |
| `ليبرت_عشوائي_راندرانج` | `librt.random.randrange` | دالة |
| `ليبرت_عشوائي_راندينت` | `librt.random.randint` | دالة |
| `ليبرت_عشوائي_سيد` | `librt.random.seed` | دالة |
| `ليبرت_عشوائي_عشوائي` | `librt.random.random` | دالة |
| `ليبرت_فيكس_ألحق` | `librt.vecs.append` | دالة |
| `ليبرت_فيكس_احذف` | `librt.vecs.remove` | دالة |
| `ليبرت_فيكس_اسحب` | `librt.vecs.pop` | دالة |
| `ليبرت_فيكس_مدّد` | `librt.vecs.extend` | دالة |
| `ليبرت_وقت_وقت` | `librt.time.time` | دالة |
| `ليبرت_ينتيرنال_اقرأ_بايتات` | `librt.internal.read_bytes` | دالة |
| `ليبرت_ينتيرنال_اقرأ_تاج` | `librt.internal.read_tag` | دالة |
| `ليبرت_ينتيرنال_اقرأ_صحيح` | `librt.internal.read_int` | دالة |
| `ليبرت_ينتيرنال_اقرأ_عشري` | `librt.internal.read_float` | دالة |
| `ليبرت_ينتيرنال_اقرأ_منطقي` | `librt.internal.read_bool` | دالة |
| `ليبرت_ينتيرنال_اقرأ_نص` | `librt.internal.read_str` | دالة |
| `ليبرت_ينتيرنال_اكتب_بايتات` | `librt.internal.write_bytes` | دالة |
| `ليبرت_ينتيرنال_اكتب_تاج` | `librt.internal.write_tag` | دالة |
| `ليبرت_ينتيرنال_اكتب_صحيح` | `librt.internal.write_int` | دالة |
| `ليبرت_ينتيرنال_اكتب_عشري` | `librt.internal.write_float` | دالة |
| `ليبرت_ينتيرنال_اكتب_منطقي` | `librt.internal.write_bool` | دالة |
| `ليبرت_ينتيرنال_اكتب_نص` | `librt.internal.write_str` | دالة |
| `ليبرت_ينتيرنال_ذاكرة_مؤقتة_فيرسيون` | `librt.internal.cache_version` | دالة |
| `ليبرت_ينتيرنال_يكستراكت_سيمبول` | `librt.internal.extract_symbol` | دالة |
