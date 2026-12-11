"""مولّد تلقائياً — مكتبة class_resolver لـ APL.

مكتبة class_resolver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية class_resolver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLASS_RESOLVER_FUNCS = {
    "كلاس_ريسولفير_أساس_أساس_ريسولفير": "class_resolver.base.BaseResolver",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_جلب_خيار": "class_resolver.base.BaseResolver.get_option",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_دوكداتا": "class_resolver.base.BaseResolver.docdata",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_ريجيستير": "class_resolver.base.BaseResolver.register",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_ريجيستير_ينتريبوينت": "class_resolver.base.BaseResolver.register_entrypoint",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_فروم_ينتريبوينت": "class_resolver.base.BaseResolver.from_entrypoint",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_لوكوب": "class_resolver.base.BaseResolver.lookup",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_ماك": "class_resolver.base.BaseResolver.make",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_ماك_ساف": "class_resolver.base.BaseResolver.make_safe",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_نورماليز": "class_resolver.base.BaseResolver.normalize",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_وبتونا_لوكوب": "class_resolver.base.BaseResolver.optuna_lookup",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_يكستراكت_اسم": "class_resolver.base.BaseResolver.extract_name",
    "كلاس_ريسولفير_أساس_أساس_ريسولفير_يكستراكت_سينونيمس": "class_resolver.base.BaseResolver.extract_synonyms",
    "كلاس_ريسولفير_أساس_ريجيستراتيون_اسم_كونفليكت": "class_resolver.base.RegistrationNameConflict",
    "كلاس_ريسولفير_أساس_ريجيستراتيون_خطأ": "class_resolver.base.RegistrationError",
    "كلاس_ريسولفير_أساس_ريجيستراتيون_سينونيم_كونفليكت": "class_resolver.base.RegistrationSynonymConflict",
    "كلاس_ريسولفير_ابي_جلب_كلس": "class_resolver.api.get_cls",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير": "class_resolver.api.ClassResolver",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_سوبورتس_ارجومينت": "class_resolver.api.ClassResolver.supports_argument",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_سيجناتور": "class_resolver.api.ClassResolver.signature",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_فروم_سوبكلاسيس": "class_resolver.api.ClassResolver.from_subclasses",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_لوكوب": "class_resolver.api.ClassResolver.lookup",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك": "class_resolver.api.ClassResolver.make",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_تابل": "class_resolver.api.ClassResolver.make_table",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_فروم_كوارجس": "class_resolver.api.ClassResolver.make_from_kwargs",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_ماك_كثير": "class_resolver.api.ClassResolver.make_many",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_نورماليز_كلس": "class_resolver.api.ClassResolver.normalize_cls",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_نورماليز_ينست": "class_resolver.api.ClassResolver.normalize_inst",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_يكستراكت_اسم": "class_resolver.api.ClassResolver.extract_name",
    "كلاس_ريسولفير_ابي_كلاس_ريسولفير_يكستراكت_سينونيمس": "class_resolver.api.ClassResolver.extract_synonyms",
    "كلاس_ريسولفير_ابي_كيورد_ارجومينت_خطأ": "class_resolver.api.KeywordArgumentError",
    "كلاس_ريسولفير_ابي_ونيكسبيكتيد_كيورد_خطأ": "class_resolver.api.UnexpectedKeywordError",
    "كلاس_ريسولفير_دوكس_حدّث_دوكسترينج_ويث_ريسولفير_مفاتيح": "class_resolver.docs.update_docstring_with_resolver_keys",
    "كلاس_ريسولفير_دوكس_ريسولفير_مفتاح": "class_resolver.docs.ResolverKey",
    "كلاس_ريسولفير_فونك_فونكتيون_ريسولفير": "class_resolver.func.FunctionResolver",
    "كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_لوكوب": "class_resolver.func.FunctionResolver.lookup",
    "كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_ماك": "class_resolver.func.FunctionResolver.make",
    "كلاس_ريسولفير_فونك_فونكتيون_ريسولفير_يكستراكت_اسم": "class_resolver.func.FunctionResolver.extract_name",
    "كلاس_ريسولفير_وتيلس_جلب_سوبكلاسيس": "class_resolver.utils.get_subclasses",
    "كلاس_ريسولفير_وتيلس_سام_مودول": "class_resolver.utils.same_module",
    "كلاس_ريسولفير_وتيلس_ماك_رد_نداء": "class_resolver.utils.make_callback",
    "كلاس_ريسولفير_وتيلس_نورماليز_نص": "class_resolver.utils.normalize_string",
    "كلاس_ريسولفير_وتيلس_نورماليز_ويث_افتراضي": "class_resolver.utils.normalize_with_default",
    "كلاس_ريسولفير_وتيلس_هل_بريفات": "class_resolver.utils.is_private",
    "كلاس_ريسولفير_وتيلس_وبجراد_إلى_تسلسل": "class_resolver.utils.upgrade_to_sequence",
}

CLASS_RESOLVER_CONSTS = {
    "كلاس_ريسولفير_أساس_TYPE_تشيكينج": "class_resolver.base.TYPE_CHECKING",
    "كلاس_ريسولفير_فيرسيون": "class_resolver.VERSION",
    "كلاس_ريسولفير_فيرسيون_فيرسيون": "class_resolver.version.VERSION",
    "كلاس_ريسولفير_وتيلس_TYPE_تشيكينج": "class_resolver.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['class_resolver', 'class_resolver.api', 'class_resolver.base', 'class_resolver.docs', 'class_resolver.func', 'class_resolver.utils', 'class_resolver.version']
IMPORT_CHECK = r"(?<![\w.])(?:class_resolver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLASS_RESOLVER_HELP = [
    "# class_resolver - مكتبة class_resolver للغة APL",
]

_CLASS_RESOLVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _class_resolver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLASS_RESOLVER_CONSTS:
        return CLASS_RESOLVER_CONSTS[word]
    if word in CLASS_RESOLVER_FUNCS:
        return CLASS_RESOLVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLASS_RESOLVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLASS_RESOLVER_TOKEN.sub(_class_resolver_replace, text)
