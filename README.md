# مكتبة scrapling للغة APL

مكتبة scrapling للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scrapling`.

## التثبيت

```
عمار مكتبة تحميل scrapling
```

أو من داخل مشروعك:

```apl
استورد scrapling
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scrapling`، فلازم تكون متسطبة:

```
pip install scrapling
```

## الكلمات اللي بتضيفها

**142 عنصراً عربياً** (الدوال: 126، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكرابلينج_بارسير_سيليكتور` | `scrapling.parser.Selector` | دالة |
| `سكرابلينج_بارسير_سيليكتور_بريتيفي` | `scrapling.parser.Selector.prettify` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد` | `scrapling.parser.Selector.find` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد_انسيستور` | `scrapling.parser.Selector.find_ancestor` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد_حسب_ريجيكس` | `scrapling.parser.Selector.find_by_regex` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد_حسب_نص` | `scrapling.parser.Selector.find_by_text` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد_سيميلار` | `scrapling.parser.Selector.find_similar` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جد_كل` | `scrapling.parser.Selector.find_all` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جسون` | `scrapling.parser.Selector.json` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جلب` | `scrapling.parser.Selector.get` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جلب_كل_نص` | `scrapling.parser.Selector.get_all_text` | دالة |
| `سكرابلينج_بارسير_سيليكتور_جيتال` | `scrapling.parser.Selector.getall` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ري` | `scrapling.parser.Selector.re` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ري_أول` | `scrapling.parser.Selector.re_first` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ريتريف` | `scrapling.parser.Selector.retrieve` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ريلوكات` | `scrapling.parser.Selector.relocate` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ساف` | `scrapling.parser.Selector.save` | دالة |
| `سكرابلينج_بارسير_سيليكتور_كس` | `scrapling.parser.Selector.css` | دالة |
| `سكرابلينج_بارسير_سيليكتور_كسباث` | `scrapling.parser.Selector.xpath` | دالة |
| `سكرابلينج_بارسير_سيليكتور_ورلجوين` | `scrapling.parser.Selector.urljoin` | دالة |
| `سكرابلينج_بارسير_سيليكتور_يتيرانسيستورس` | `scrapling.parser.Selector.iterancestors` | دالة |
| `سكرابلينج_بارسير_سيليكتور_يكستراكت` | `scrapling.parser.Selector.extract` | دالة |
| `سكرابلينج_بارسير_سيليكتور_يكستراكت_أول` | `scrapling.parser.Selector.extract_first` | دالة |
| `سكرابلينج_بارسير_سيليكتور_يملك_كلاس` | `scrapling.parser.Selector.has_class` | دالة |
| `سكرابلينج_بارسير_سيليكتورس` | `scrapling.parser.Selectors` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_جلب` | `scrapling.parser.Selectors.get` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_جيتال` | `scrapling.parser.Selectors.getall` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_ري` | `scrapling.parser.Selectors.re` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_ري_أول` | `scrapling.parser.Selectors.re_first` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_سيرتش` | `scrapling.parser.Selectors.search` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_صفّي` | `scrapling.parser.Selectors.filter` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_كس` | `scrapling.parser.Selectors.css` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_كسباث` | `scrapling.parser.Selectors.xpath` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_يكستراكت` | `scrapling.parser.Selectors.extract` | دالة |
| `سكرابلينج_بارسير_سيليكتورس_يكستراكت_أول` | `scrapling.parser.Selectors.extract_first` | دالة |
| `سكرابلينج_كور_ترانسلاتور_HTML_ترانسلاتور` | `scrapling.core.translator.HTMLTranslator` | دالة |
| `سكرابلينج_كور_ترانسلاتور_HTML_ترانسلاتور_كس_إلى_كسباث` | `scrapling.core.translator.HTMLTranslator.css_to_xpath` | دالة |
| `سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر` | `scrapling.core.translator.XPathExpr` | دالة |
| `سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر_اربط` | `scrapling.core.translator.XPathExpr.join` | دالة |
| `سكرابلينج_كور_ترانسلاتور_X_مسار_يكسبر_فروم_كسباث` | `scrapling.core.translator.XPathExpr.from_xpath` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول` | `scrapling.core.translator.TranslatorProtocol` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول_كس_إلى_كسباث` | `scrapling.core.translator.TranslatorProtocol.css_to_xpath` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_بروتوكول_كسباث_يليمينت` | `scrapling.core.translator.TranslatorProtocol.xpath_element` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين` | `scrapling.core.translator.TranslatorMixin` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_اتر_فونكتيونال_بسيودو_يليمينت` | `scrapling.core.translator.TranslatorMixin.xpath_attr_functional_pseudo_element` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_بسيودو_يليمينت` | `scrapling.core.translator.TranslatorMixin.xpath_pseudo_element` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_نص_سيمبل_بسيودو_يليمينت` | `scrapling.core.translator.TranslatorMixin.xpath_text_simple_pseudo_element` | دالة |
| `سكرابلينج_كور_ترانسلاتور_ترانسلاتور_ميكسين_كسباث_يليمينت` | `scrapling.core.translator.TranslatorMixin.xpath_element` | دالة |
| `سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين` | `scrapling.core.storage.StorageSystemMixin` | دالة |
| `سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين_ريتريف` | `scrapling.core.storage.StorageSystemMixin.retrieve` | دالة |
| `سكرابلينج_كور_ستوراج_ستوراج_سيستيم_ميكسين_ساف` | `scrapling.core.storage.StorageSystemMixin.save` | دالة |
| `سكرابلينج_كور_شيل_ريكويست` | `scrapling.core.shell.Request` | دالة |
| `سكرابلينج_كور_شيل_شو_باج_ين_بروسير` | `scrapling.core.shell.show_page_in_browser` | دالة |
| `سكرابلينج_كور_شيل_كورل_بارسير` | `scrapling.core.shell.CurlParser` | دالة |
| `سكرابلينج_كور_شيل_كورل_بارسير_بارس` | `scrapling.core.shell.CurlParser.parse` | دالة |
| `سكرابلينج_كور_شيل_كورل_بارسير_كونفيرت_2_فيتشير` | `scrapling.core.shell.CurlParser.convert2fetcher` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل` | `scrapling.core.shell.CustomShell` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_إنشاء_غلاف` | `scrapling.core.shell.CustomShell.create_wrapper` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_بانير` | `scrapling.core.shell.CustomShell.banner` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_بدء` | `scrapling.core.shell.CustomShell.start` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_جلب_ناميسباك` | `scrapling.core.shell.CustomShell.get_namespace` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_حدّث_باج` | `scrapling.core.shell.CustomShell.update_page` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_شو_هيلب` | `scrapling.core.shell.CustomShell.show_help` | دالة |
| `سكرابلينج_كور_شيل_كوستوم_شيل_ينيت_كومبونينتس` | `scrapling.core.shell.CustomShell.init_components` | دالة |
| `سكرابلينج_كور_شيل_كونفيرتور` | `scrapling.core.shell.Convertor` | دالة |
| `سكرابلينج_كور_شيل_كونفيرتور_اكتب_كونتينت_إلى_ملف` | `scrapling.core.shell.Convertor.write_content_to_file` | دالة |
| `سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير` | `scrapling.core.shell.NoExitArgumentParser` | دالة |
| `سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير_خطأ` | `scrapling.core.shell.NoExitArgumentParser.error` | دالة |
| `سكرابلينج_كور_شيل_نو_يكسيت_ارجومينت_بارسير_يكسيت` | `scrapling.core.shell.NoExitArgumentParser.exit` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير` | `scrapling.core.custom_types.AttributesHandler` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير_جلب` | `scrapling.core.custom_types.AttributesHandler.get` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_اتريبوتيس_هاندلير_سيرتش_قيم` | `scrapling.core.custom_types.AttributesHandler.search_values` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير` | `scrapling.core.custom_types.TextHandler` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_اربط` | `scrapling.core.custom_types.TextHandler.join` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ترانسلات` | `scrapling.core.custom_types.TextHandler.translate` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_تيتل` | `scrapling.core.custom_types.TextHandler.title` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جسون` | `scrapling.core.custom_types.TextHandler.json` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جلب` | `scrapling.core.custom_types.TextHandler.get` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_جيتال` | `scrapling.core.custom_types.TextHandler.getall` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رتّب` | `scrapling.core.custom_types.TextHandler.sort` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رجوست` | `scrapling.core.custom_types.TextHandler.rjust` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_رستريب` | `scrapling.core.custom_types.TextHandler.rstrip` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ري` | `scrapling.core.custom_types.TextHandler.re` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ري_أول` | `scrapling.core.custom_types.TextHandler.re_first` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ريبلاك` | `scrapling.core.custom_types.TextHandler.replace` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_زفيل` | `scrapling.core.custom_types.TextHandler.zfill` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_ستريب` | `scrapling.core.custom_types.TextHandler.strip` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_سوابكاس` | `scrapling.core.custom_types.TextHandler.swapcase` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_سينتير` | `scrapling.core.custom_types.TextHandler.center` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_فورمات` | `scrapling.core.custom_types.TextHandler.format` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_فورمات_طبّق` | `scrapling.core.custom_types.TextHandler.format_map` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_قسّم` | `scrapling.core.custom_types.TextHandler.split` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كابيتاليز` | `scrapling.core.custom_types.TextHandler.capitalize` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كاسيفولد` | `scrapling.core.custom_types.TextHandler.casefold` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_كلين` | `scrapling.core.custom_types.TextHandler.clean` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لجوست` | `scrapling.core.custom_types.TextHandler.ljust` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لستريب` | `scrapling.core.custom_types.TextHandler.lstrip` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_لوير` | `scrapling.core.custom_types.TextHandler.lower` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_وبير` | `scrapling.core.custom_types.TextHandler.upper` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكسباندتابس` | `scrapling.core.custom_types.TextHandler.expandtabs` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكستراكت` | `scrapling.core.custom_types.TextHandler.extract` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندلير_يكستراكت_أول` | `scrapling.core.custom_types.TextHandler.extract_first` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس` | `scrapling.core.custom_types.TextHandlers` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_جلب` | `scrapling.core.custom_types.TextHandlers.get` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_جيتال` | `scrapling.core.custom_types.TextHandlers.getall` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_ري` | `scrapling.core.custom_types.TextHandlers.re` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_ري_أول` | `scrapling.core.custom_types.TextHandlers.re_first` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_يكستراكت` | `scrapling.core.custom_types.TextHandlers.extract` | دالة |
| `سكرابلينج_كور_كوستوم_أنواع_نص_هاندليرس_يكستراكت_أول` | `scrapling.core.custom_types.TextHandlers.extract_first` | دالة |
| `سكرابلينج_كور_ميكسينس_سيليكتورس_جينيراتيون` | `scrapling.core.mixins.SelectorsGeneration` | دالة |
| `سكرابلينج_ينتيجراتيونس_سكرابي_سكرابلينج_ريسبونس` | `scrapling.integrations.scrapy.scrapling_response` | دالة |
| `سكرابلينج_ينتيجراتيونس_سكرابي_كونفيرت_ريسبونس` | `scrapling.integrations.scrapy.convert_response` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_بروكسي_روتاتور` | `scrapling.engines.toolbelt.proxy_rotation.ProxyRotator` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_بروكسي_روتاتور_جلب_بروكسي` | `scrapling.engines.toolbelt.proxy_rotation.ProxyRotator.get_proxy` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_سيكليك_روتاتيون` | `scrapling.engines.toolbelt.proxy_rotation.cyclic_rotation` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_بروكسي_روتاتيون_هل_بروكسي_خطأ` | `scrapling.engines.toolbelt.proxy_rotation.is_proxy_error` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_فينجيربرينتس_جينيرات_هيديرس` | `scrapling.engines.toolbelt.fingerprints.generate_headers` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير` | `scrapling.engines.toolbelt.custom.BaseFetcher` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_ديسبلي_إعداد` | `scrapling.engines.toolbelt.custom.BaseFetcher.display_config` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_ستوراج` | `scrapling.engines.toolbelt.custom.BaseFetcher.storage` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_أساس_فيتشير_كونفيجور` | `scrapling.engines.toolbelt.custom.BaseFetcher.configure` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس` | `scrapling.engines.toolbelt.custom.Response` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس_فولو` | `scrapling.engines.toolbelt.custom.Response.follow` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_ريسبونس_ماركدون` | `scrapling.engines.toolbelt.custom.Response.markdown` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_ستاتوس_نص` | `scrapling.engines.toolbelt.custom.StatusText` | دالة |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_ستاتوس_نص_جلب` | `scrapling.engines.toolbelt.custom.StatusText.get` | دالة |
| `سكرابلينج_TYPE_تشيكينج` | `scrapling.TYPE_CHECKING` | ثابت |
| `سكرابلينج_بارسير_TYPE_تشيكينج` | `scrapling.parser.TYPE_CHECKING` | ثابت |
| `سكرابلينج_فيتشيرس_TYPE_تشيكينج` | `scrapling.fetchers.TYPE_CHECKING` | ثابت |
| `سكرابلينج_كور_شيل_DEBUG` | `scrapling.core.shell.DEBUG` | ثابت |
| `سكرابلينج_كور_شيل_ERROR` | `scrapling.core.shell.ERROR` | ثابت |
| `سكرابلينج_كور_شيل_FATAL` | `scrapling.core.shell.FATAL` | ثابت |
| `سكرابلينج_كور_شيل_INFO` | `scrapling.core.shell.INFO` | ثابت |
| `سكرابلينج_كور_شيل_دوتال` | `scrapling.core.shell.DOTALL` | ثابت |
| `سكرابلينج_كور_شيل_سوبريس` | `scrapling.core.shell.SUPPRESS` | ثابت |
| `سكرابلينج_كور_شيل_كريتيكال` | `scrapling.core.shell.CRITICAL` | ثابت |
| `سكرابلينج_كور_شيل_وارنينج` | `scrapling.core.shell.WARNING` | ثابت |
| `سكرابلينج_كور_شيل_يجنوريكاس` | `scrapling.core.shell.IGNORECASE` | ثابت |
| `سكرابلينج_كور_كوستوم_أنواع_ونيكود` | `scrapling.core.custom_types.UNICODE` | ثابت |
| `سكرابلينج_كور_كوستوم_أنواع_يجنوريكاس` | `scrapling.core.custom_types.IGNORECASE` | ثابت |
| `سكرابلينج_ينجينيس_تولبيلت_فينجيربرينتس_مينيموم_فيرسيون` | `scrapling.engines.toolbelt.fingerprints.MINIMUM_VERSION` | ثابت |
| `سكرابلينج_ينجينيس_تولبيلت_كوستوم_TYPE_تشيكينج` | `scrapling.engines.toolbelt.custom.TYPE_CHECKING` | ثابت |
