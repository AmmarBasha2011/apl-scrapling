"""مولّد تلقائياً — مكتبة scrapling لـ APL.

مكتبة scrapling للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapling، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPLING_FUNCS = {
    "سكرابلينج_بارسير_سيليكتور": "scrapling.parser.Selector",
    "سكرابلينج_بارسير_سيليكتور_بريتيفي": "scrapling.parser.Selector.prettify",
    "سكرابلينج_بارسير_سيليكتور_جد": "scrapling.parser.Selector.find",
    "سكرابلينج_بارسير_سيليكتور_جد_انسيستور": "scrapling.parser.Selector.find_ancestor",
    "سكرابلينج_بارسير_سيليكتور_جد_حسب_ريجيكس": "scrapling.parser.Selector.find_by_regex",
    "سكرابلينج_بارسير_سيليكتور_جد_حسب_نص": "scrapling.parser.Selector.find_by_text",
    "سكرابلينج_بارسير_سيليكتور_جد_سيميلار": "scrapling.parser.Selector.find_similar",
    "سكرابلينج_بارسير_سيليكتور_جد_كل": "scrapling.parser.Selector.find_all",
    "سكرابلينج_بارسير_سيليكتور_جسون": "scrapling.parser.Selector.json",
    "سكرابلينج_بارسير_سيليكتور_جلب": "scrapling.parser.Selector.get",
    "سكرابلينج_بارسير_سيليكتور_جلب_كل_نص": "scrapling.parser.Selector.get_all_text",
    "سكرابلينج_بارسير_سيليكتور_جيتال": "scrapling.parser.Selector.getall",
    "سكرابلينج_بارسير_سيليكتور_ري": "scrapling.parser.Selector.re",
    "سكرابلينج_بارسير_سيليكتور_ري_أول": "scrapling.parser.Selector.re_first",
    "سكرابلينج_بارسير_سيليكتور_ريتريف": "scrapling.parser.Selector.retrieve",
    "سكرابلينج_بارسير_سيليكتور_ريلوكات": "scrapling.parser.Selector.relocate",
    "سكرابلينج_بارسير_سيليكتور_ساف": "scrapling.parser.Selector.save",
    "سكرابلينج_بارسير_سيليكتور_كس": "scrapling.parser.Selector.css",
    "سكرابلينج_بارسير_سيليكتور_كسباث": "scrapling.parser.Selector.xpath",
    "سكرابلينج_بارسير_سيليكتور_ورلجوين": "scrapling.parser.Selector.urljoin",
    "سكرابلينج_بارسير_سيليكتور_يتيرانسيستورس": "scrapling.parser.Selector.iterancestors",
    "سكرابلينج_بارسير_سيليكتور_يكستراكت": "scrapling.parser.Selector.extract",
    "سكرابلينج_بارسير_سيليكتور_يكستراكت_أول": "scrapling.parser.Selector.extract_first",
    "سكرابلينج_بارسير_سيليكتور_يملك_كلاس": "scrapling.parser.Selector.has_class",
    "سكرابلينج_بارسير_سيليكتورس": "scrapling.parser.Selectors",
    "سكرابلينج_بارسير_سيليكتورس_جلب": "scrapling.parser.Selectors.get",
    "سكرابلينج_بارسير_سيليكتورس_جيتال": "scrapling.parser.Selectors.getall",
    "سكرابلينج_بارسير_سيليكتورس_ري": "scrapling.parser.Selectors.re",
    "سكرابلينج_بارسير_سيليكتورس_ري_أول": "scrapling.parser.Selectors.re_first",
    "سكرابلينج_بارسير_سيليكتورس_سيرتش": "scrapling.parser.Selectors.search",
    "سكرابلينج_بارسير_سيليكتورس_صفّي": "scrapling.parser.Selectors.filter",
    "سكرابلينج_بارسير_سيليكتورس_كس": "scrapling.parser.Selectors.css",
    "سكرابلينج_بارسير_سيليكتورس_كسباث": "scrapling.parser.Selectors.xpath",
    "سكرابلينج_بارسير_سيليكتورس_يكستراكت": "scrapling.parser.Selectors.extract",
    "سكرابلينج_بارسير_سيليكتورس_يكستراكت_أول": "scrapling.parser.Selectors.extract_first",
    "سكرابلينج_كور_ترانسلاتور_HTML_ترانسلاتور": "scrapling.core.translator.HTMLTranslator",
    "سكرابلينج_كور_ترانسلاتور_HTML_ترانسلاتور_كس_إلى_كسباث": "scrapling.core.translator.HTMLTranslator.css_to_xpath",
    "سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر": "scrapling.core.translator.XPathExpr",
    "سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر_اربط": "scrapling.core.translator.XPathExpr.join",
    "سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر_فروم_كسباث": "scrapling.core.translator.XPathExpr.from_xpath",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول": "scrapling.core.translator.TranslatorProtocol",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول_كس_إلى_كسباث": "scrapling.core.translator.TranslatorProtocol.css_to_xpath",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول_كسباث_يليمينت": "scrapling.core.translator.TranslatorProtocol.xpath_element",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين": "scrapling.core.translator.TranslatorMixin",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_اتر_فونكتيونال_بسيودو_يليمينت": "scrapling.core.translator.TranslatorMixin.xpath_attr_functional_pseudo_element",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_بسيودو_يليمينت": "scrapling.core.translator.TranslatorMixin.xpath_pseudo_element",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_نص_سيمبل_بسيودو_يليمينت": "scrapling.core.translator.TranslatorMixin.xpath_text_simple_pseudo_element",
    "سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_يليمينت": "scrapling.core.translator.TranslatorMixin.xpath_element",
    "سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين": "scrapling.core.storage.StorageSystemMixin",
    "سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين_ريتريف": "scrapling.core.storage.StorageSystemMixin.retrieve",
    "سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين_ساف": "scrapling.core.storage.StorageSystemMixin.save",
    "سكرابلينج_كور_شيل_ريكويست": "scrapling.core.shell.Request",
    "سكرابلينج_كور_شيل_شو_باج_ين_بروسير": "scrapling.core.shell.show_page_in_browser",
    "سكرابلينج_كور_شيل_كورل_بارسير": "scrapling.core.shell.CurlParser",
    "سكرابلينج_كور_شيل_كورل_بارسير_بارس": "scrapling.core.shell.CurlParser.parse",
    "سكرابلينج_كور_شيل_كورل_بارسير_كونفيرت_2_فيتشير": "scrapling.core.shell.CurlParser.convert2fetcher",
    "سكرابلينج_كور_شيل_كوستوم_شيل": "scrapling.core.shell.CustomShell",
    "سكرابلينج_كور_شيل_كوستوم_شيل_إنشاء_غلاف": "scrapling.core.shell.CustomShell.create_wrapper",
    "سكرابلينج_كور_شيل_كوستوم_شيل_بانير": "scrapling.core.shell.CustomShell.banner",
    "سكرابلينج_كور_شيل_كوستوم_شيل_بدء": "scrapling.core.shell.CustomShell.start",
    "سكرابلينج_كور_شيل_كوستوم_شيل_جلب_ناميسباك": "scrapling.core.shell.CustomShell.get_namespace",
    "سكرابلينج_كور_شيل_كوستوم_شيل_حدّث_باج": "scrapling.core.shell.CustomShell.update_page",
    "سكرابلينج_كور_شيل_كوستوم_شيل_شو_هيلب": "scrapling.core.shell.CustomShell.show_help",
    "سكرابلينج_كور_شيل_كوستوم_شيل_ينيت_كومبونينتس": "scrapling.core.shell.CustomShell.init_components",
    "سكرابلينج_كور_شيل_كونفيرتور": "scrapling.core.shell.Convertor",
    "سكرابلينج_كور_شيل_كونفيرتور_اكتب_كونتينت_إلى_ملف": "scrapling.core.shell.Convertor.write_content_to_file",
    "سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير": "scrapling.core.shell.NoExitArgumentParser",
    "سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير_خطأ": "scrapling.core.shell.NoExitArgumentParser.error",
    "سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير_يكسيت": "scrapling.core.shell.NoExitArgumentParser.exit",
    "سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير": "scrapling.core.custom_types.AttributesHandler",
    "سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير_جلب": "scrapling.core.custom_types.AttributesHandler.get",
    "سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير_سيرتش_قيم": "scrapling.core.custom_types.AttributesHandler.search_values",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير": "scrapling.core.custom_types.TextHandler",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_اربط": "scrapling.core.custom_types.TextHandler.join",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ترانسلات": "scrapling.core.custom_types.TextHandler.translate",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_تيتل": "scrapling.core.custom_types.TextHandler.title",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جسون": "scrapling.core.custom_types.TextHandler.json",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جلب": "scrapling.core.custom_types.TextHandler.get",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جيتال": "scrapling.core.custom_types.TextHandler.getall",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رتّب": "scrapling.core.custom_types.TextHandler.sort",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رجوست": "scrapling.core.custom_types.TextHandler.rjust",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رستريب": "scrapling.core.custom_types.TextHandler.rstrip",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ري": "scrapling.core.custom_types.TextHandler.re",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ري_أول": "scrapling.core.custom_types.TextHandler.re_first",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ريبلاك": "scrapling.core.custom_types.TextHandler.replace",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_زفيل": "scrapling.core.custom_types.TextHandler.zfill",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ستريب": "scrapling.core.custom_types.TextHandler.strip",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_سوابكاس": "scrapling.core.custom_types.TextHandler.swapcase",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_سينتير": "scrapling.core.custom_types.TextHandler.center",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_فورمات": "scrapling.core.custom_types.TextHandler.format",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_فورمات_طبّق": "scrapling.core.custom_types.TextHandler.format_map",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_قسّم": "scrapling.core.custom_types.TextHandler.split",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كابيتاليز": "scrapling.core.custom_types.TextHandler.capitalize",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كاسيفولد": "scrapling.core.custom_types.TextHandler.casefold",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كلين": "scrapling.core.custom_types.TextHandler.clean",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لجوست": "scrapling.core.custom_types.TextHandler.ljust",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لستريب": "scrapling.core.custom_types.TextHandler.lstrip",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لوير": "scrapling.core.custom_types.TextHandler.lower",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_وبير": "scrapling.core.custom_types.TextHandler.upper",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكسباندتابس": "scrapling.core.custom_types.TextHandler.expandtabs",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكستراكت": "scrapling.core.custom_types.TextHandler.extract",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكستراكت_أول": "scrapling.core.custom_types.TextHandler.extract_first",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس": "scrapling.core.custom_types.TextHandlers",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_جلب": "scrapling.core.custom_types.TextHandlers.get",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_جيتال": "scrapling.core.custom_types.TextHandlers.getall",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_ري": "scrapling.core.custom_types.TextHandlers.re",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_ري_أول": "scrapling.core.custom_types.TextHandlers.re_first",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_يكستراكت": "scrapling.core.custom_types.TextHandlers.extract",
    "سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_يكستراكت_أول": "scrapling.core.custom_types.TextHandlers.extract_first",
    "سكرابلينج_كور_ميكسينس_سيليكتورس_جينيراتيون": "scrapling.core.mixins.SelectorsGeneration",
    "سكرابلينج_ينتيجراتيونس_سكرابي_سكرابلينج_ريسبونس": "scrapling.integrations.scrapy.scrapling_response",
    "سكرابلينج_ينتيجراتيونس_سكرابي_كونفيرت_ريسبونس": "scrapling.integrations.scrapy.convert_response",
    "سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_بروكسي_روتاتور": "scrapling.engines.toolbelt.proxy_rotation.ProxyRotator",
    "سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_بروكسي_روتاتور_جلب_بروكسي": "scrapling.engines.toolbelt.proxy_rotation.ProxyRotator.get_proxy",
    "سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_سيكليك_روتاتيون": "scrapling.engines.toolbelt.proxy_rotation.cyclic_rotation",
    "سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_هل_بروكسي_خطأ": "scrapling.engines.toolbelt.proxy_rotation.is_proxy_error",
    "سكرابلينج_ينجينيس_تولبيلت_فينجيربرينتس_جينيرات_هيديرس": "scrapling.engines.toolbelt.fingerprints.generate_headers",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير": "scrapling.engines.toolbelt.custom.BaseFetcher",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_ديسبلي_إعداد": "scrapling.engines.toolbelt.custom.BaseFetcher.display_config",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_ستوراج": "scrapling.engines.toolbelt.custom.BaseFetcher.storage",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_كونفيجور": "scrapling.engines.toolbelt.custom.BaseFetcher.configure",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس": "scrapling.engines.toolbelt.custom.Response",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس_فولو": "scrapling.engines.toolbelt.custom.Response.follow",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس_ماركدون": "scrapling.engines.toolbelt.custom.Response.markdown",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_ستاتوس_نص": "scrapling.engines.toolbelt.custom.StatusText",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_ستاتوس_نص_جلب": "scrapling.engines.toolbelt.custom.StatusText.get",
}

SCRAPLING_CONSTS = {
    "سكرابلينج_TYPE_تشيكينج": "scrapling.TYPE_CHECKING",
    "سكرابلينج_بارسير_TYPE_تشيكينج": "scrapling.parser.TYPE_CHECKING",
    "سكرابلينج_فيتشيرس_TYPE_تشيكينج": "scrapling.fetchers.TYPE_CHECKING",
    "سكرابلينج_كور_شيل_DEBUG": "scrapling.core.shell.DEBUG",
    "سكرابلينج_كور_شيل_ERROR": "scrapling.core.shell.ERROR",
    "سكرابلينج_كور_شيل_FATAL": "scrapling.core.shell.FATAL",
    "سكرابلينج_كور_شيل_INFO": "scrapling.core.shell.INFO",
    "سكرابلينج_كور_شيل_دوتال": "scrapling.core.shell.DOTALL",
    "سكرابلينج_كور_شيل_سوبريس": "scrapling.core.shell.SUPPRESS",
    "سكرابلينج_كور_شيل_كريتيكال": "scrapling.core.shell.CRITICAL",
    "سكرابلينج_كور_شيل_وارنينج": "scrapling.core.shell.WARNING",
    "سكرابلينج_كور_شيل_يجنوريكاس": "scrapling.core.shell.IGNORECASE",
    "سكرابلينج_كور_كوستوم_أنواع_ونيكود": "scrapling.core.custom_types.UNICODE",
    "سكرابلينج_كور_كوستوم_أنواع_يجنوريكاس": "scrapling.core.custom_types.IGNORECASE",
    "سكرابلينج_ينجينيس_تولبيلت_فينجيربرينتس_مينيموم_فيرسيون": "scrapling.engines.toolbelt.fingerprints.MINIMUM_VERSION",
    "سكرابلينج_ينجينيس_تولبيلت_كوستوم_TYPE_تشيكينج": "scrapling.engines.toolbelt.custom.TYPE_CHECKING",
}

IMPORT_MODULES = ['scrapling', 'scrapling.core.custom_types', 'scrapling.core.mixins', 'scrapling.core.shell', 'scrapling.core.storage', 'scrapling.core.translator', 'scrapling.engines.toolbelt.custom', 'scrapling.engines.toolbelt.fingerprints', 'scrapling.engines.toolbelt.proxy_rotation', 'scrapling.fetchers', 'scrapling.integrations.scrapy', 'scrapling.parser']
IMPORT_CHECK = r"(?<![\w.])(?:scrapling)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPLING_HELP = [
    "# scrapling - مكتبة scrapling للغة APL",
]

_SCRAPLING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapling_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPLING_CONSTS:
        return SCRAPLING_CONSTS[word]
    if word in SCRAPLING_FUNCS:
        return SCRAPLING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPLING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPLING_TOKEN.sub(_scrapling_replace, text)
