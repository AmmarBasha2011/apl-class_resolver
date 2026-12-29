Last updated: 2026-12-11

# مكتبة class_resolver للغة APL

مكتبة class_resolver للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `class_resolver`.

## التثبيت

```
عمار مكتبة تحميل class_resolver
```

أو من داخل مشروعك:

```apl
استورد class_resolver
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `class_resolver`، فلازم تكون متسطبة:

```
pip install class-resolver
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 45، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلاس_ريسولفير_أساس_أساس_ريسولفير` | `class_resolver.base.BaseResolver` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_جلب_خيار` | `class_resolver.base.BaseResolver.get_option` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_دوكداتا` | `class_resolver.base.BaseResolver.docdata` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_ريجيستير` | `class_resolver.base.BaseResolver.register` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_ريجيستير_ينتريبوينت` | `class_resolver.base.BaseResolver.register_entrypoint` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_فروم_ينتريبوينت` | `class_resolver.base.BaseResolver.from_entrypoint` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_لوكوب` | `class_resolver.base.BaseResolver.lookup` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_ماك` | `class_resolver.base.BaseResolver.make` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_ماك_ساف` | `class_resolver.base.BaseResolver.make_safe` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_نورماليز` | `class_resolver.base.BaseResolver.normalize` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_وبتونا_لوكوب` | `class_resolver.base.BaseResolver.optuna_lookup` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_يكستراكت_اسم` | `class_resolver.base.BaseResolver.extract_name` | دالة |
| `كلاس_ريسولفير_أساس_أساس_ريسولفير_يكستراكت_سينونيمس` | `class_resolver.base.BaseResolver.extract_synonyms` | دالة |
| `كلاس_ريسولفير_أساس_ريجيستراتيون_اسم_كونفليكت` | `class_resolver.base.RegistrationNameConflict` | دالة |
| `كلاس_ريسولفير_أساس_ريجيستراتيون_خطأ` | `class_resolver.base.RegistrationError` | دالة |
| `كلاس_ريسولفير_أساس_ريجيستراتيون_سينونيم_كونفليكت` | `class_resolver.base.RegistrationSynonymConflict` | دالة |
| `كلاس_ريسولفير_ابي_جلب_كلس` | `class_resolver.api.get_cls` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير` | `class_resolver.api.ClassResolver` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_سوبورتس_ارجومينت` | `class_resolver.api.ClassResolver.supports_argument` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_سيجناتور` | `class_resolver.api.ClassResolver.signature` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_فروم_سوبكلاسيس` | `class_resolver.api.ClassResolver.from_subclasses` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_لوكوب` | `class_resolver.api.ClassResolver.lookup` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك` | `class_resolver.api.ClassResolver.make` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_تابل` | `class_resolver.api.ClassResolver.make_table` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_فروم_كوارجس` | `class_resolver.api.ClassResolver.make_from_kwargs` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_كثير` | `class_resolver.api.ClassResolver.make_many` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_نورماليز_كلس` | `class_resolver.api.ClassResolver.normalize_cls` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_نورماليز_ينست` | `class_resolver.api.ClassResolver.normalize_inst` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_يكستراكت_اسم` | `class_resolver.api.ClassResolver.extract_name` | دالة |
| `كلاس_ريسولفير_ابي_كلاس_ريسولفير_يكستراكت_سينونيمس` | `class_resolver.api.ClassResolver.extract_synonyms` | دالة |
| `كلاس_ريسولفير_ابي_كيورد_ارجومينت_خطأ` | `class_resolver.api.KeywordArgumentError` | دالة |
| `كلاس_ريسولفير_ابي_ونيكسبيكتيد_كيورد_خطأ` | `class_resolver.api.UnexpectedKeywordError` | دالة |
| `كلاس_ريسولفير_دوكس_حدّث_دوكسترينج_ويث_ريسولفير_مفاتيح` | `class_resolver.docs.update_docstring_with_resolver_keys` | دالة |
| `كلاس_ريسولفير_دوكس_ريسولفير_مفتاح` | `class_resolver.docs.ResolverKey` | دالة |
| `كلاس_ريسولفير_فونك_فونكتيون_ريسولفير` | `class_resolver.func.FunctionResolver` | دالة |
| `كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_لوكوب` | `class_resolver.func.FunctionResolver.lookup` | دالة |
| `كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_ماك` | `class_resolver.func.FunctionResolver.make` | دالة |
| `كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_يكستراكت_اسم` | `class_resolver.func.FunctionResolver.extract_name` | دالة |
| `كلاس_ريسولفير_وتيلس_جلب_سوبكلاسيس` | `class_resolver.utils.get_subclasses` | دالة |
| `كلاس_ريسولفير_وتيلس_سام_مودول` | `class_resolver.utils.same_module` | دالة |
| `كلاس_ريسولفير_وتيلس_ماك_رد_نداء` | `class_resolver.utils.make_callback` | دالة |
| `كلاس_ريسولفير_وتيلس_نورماليز_نص` | `class_resolver.utils.normalize_string` | دالة |
| `كلاس_ريسولفير_وتيلس_نورماليز_ويث_افتراضي` | `class_resolver.utils.normalize_with_default` | دالة |
| `كلاس_ريسولفير_وتيلس_هل_بريفات` | `class_resolver.utils.is_private` | دالة |
| `كلاس_ريسولفير_وتيلس_وبجراد_إلى_تسلسل` | `class_resolver.utils.upgrade_to_sequence` | دالة |
| `كلاس_ريسولفير_أساس_TYPE_تشيكينج` | `class_resolver.base.TYPE_CHECKING` | ثابت |
| `كلاس_ريسولفير_فيرسيون` | `class_resolver.VERSION` | ثابت |
| `كلاس_ريسولفير_فيرسيون_فيرسيون` | `class_resolver.version.VERSION` | ثابت |
| `كلاس_ريسولفير_وتيلس_TYPE_تشيكينج` | `class_resolver.utils.TYPE_CHECKING` | ثابت |
