# مكتبة structlog للغة APL

تسجيل سجلات مهيكلة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `structlog`.

## التثبيت

```
عمار مكتبة تحميل structlog
```

أو من داخل مشروعك:

```apl
استورد structlog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `structlog`، فلازم تكون متسطبة:

```
pip install structlog
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 162، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستركتلج_بروسيسورس_JSON_رينديرير` | `structlog.processors.JSONRenderer` | دالة |
| `ستركتلج_بروسيسورس_استثناء_بريتي_برينتير` | `structlog.processors.ExceptionPrettyPrinter` | دالة |
| `ستركتلج_بروسيسورس_استثناء_رينديرير` | `structlog.processors.ExceptionRenderer` | دالة |
| `ستركتلج_بروسيسورس_ستاك_معلومات_رينديرير` | `structlog.processors.StackInfoRenderer` | دالة |
| `ستركتلج_بروسيسورس_كالسيت_باراميتير` | `structlog.processors.CallsiteParameter` | دالة |
| `ستركتلج_بروسيسورس_كالسيت_باراميتير_ادير` | `structlog.processors.CallsiteParameterAdder` | دالة |
| `ستركتلج_بروسيسورس_لوجفمت_رينديرير` | `structlog.processors.LogfmtRenderer` | دالة |
| `ستركتلج_بروسيسورس_مفتاح_قيمة_رينديرير` | `structlog.processors.KeyValueRenderer` | دالة |
| `ستركتلج_بروسيسورس_ميب_وقت_ستامبير` | `structlog.processors.MaybeTimeStamper` | دالة |
| `ستركتلج_بروسيسورس_وقت_ستامبير` | `structlog.processors.TimeStamper` | دالة |
| `ستركتلج_بروسيسورس_ونيكود_ديكودير` | `structlog.processors.UnicodeDecoder` | دالة |
| `ستركتلج_بروسيسورس_ونيكود_ينكودير` | `structlog.processors.UnicodeEncoder` | دالة |
| `ستركتلج_بروسيسورس_يفينت_رينامير` | `structlog.processors.EventRenamer` | دالة |
| `ستركتلج_تراسيباكس_إلى_ريبر` | `structlog.tracebacks.to_repr` | دالة |
| `ستركتلج_تراسيباكس_استثناء_قاموس_ترانسفورمير` | `structlog.tracebacks.ExceptionDictTransformer` | دالة |
| `ستركتلج_تراسيباكس_تراك` | `structlog.tracebacks.Trace` | دالة |
| `ستركتلج_تراسيباكس_ساف_نص` | `structlog.tracebacks.safe_str` | دالة |
| `ستركتلج_تراسيباكس_ستاك` | `structlog.tracebacks.Stack` | دالة |
| `ستركتلج_تراسيباكس_سينتاكس_خطأ` | `structlog.tracebacks.SyntaxError_` | دالة |
| `ستركتلج_تراسيباكس_فرام` | `structlog.tracebacks.Frame` | دالة |
| `ستركتلج_تراسيباكس_يكستراكت` | `structlog.tracebacks.extract` | دالة |
| `ستركتلج_تويستيد_JSON_رينديرير` | `structlog.twisted.JSONRenderer` | دالة |
| `ستركتلج_تويستيد_JSON_سجل_وبسيرفير_غلاف` | `structlog.twisted.JSONLogObserverWrapper` | دالة |
| `ستركتلج_تويستيد_باوند_لوجير` | `structlog.twisted.BoundLogger` | دالة |
| `ستركتلج_تويستيد_باوند_لوجير_مسج` | `structlog.twisted.BoundLogger.msg` | دالة |
| `ستركتلج_تويستيد_باوند_لوجير_ير` | `structlog.twisted.BoundLogger.err` | دالة |
| `ستركتلج_تويستيد_بلين_JSON_ستد_اوت_لوجير` | `structlog.twisted.plainJSONStdOutLogger` | دالة |
| `ستركتلج_تويستيد_بلين_ملف_سجل_وبسيرفير` | `structlog.twisted.PlainFileLogObserver` | دالة |
| `ستركتلج_تويستيد_ريبر_غلاف` | `structlog.twisted.ReprWrapper` | دالة |
| `ستركتلج_تويستيد_لوجير_فاكتوري` | `structlog.twisted.LoggerFactory` | دالة |
| `ستركتلج_تويستيد_يفينت_ادابتير` | `structlog.twisted.EventAdapter` | دالة |
| `ستركتلج_تيبينج_استثناء_ترانسفورمير` | `structlog.typing.ExceptionTransformer` | دالة |
| `ستركتلج_تيبينج_بيندابل_لوجير` | `structlog.typing.BindableLogger` | دالة |
| `ستركتلج_تيبينج_بيندابل_لوجير_بيند` | `structlog.typing.BindableLogger.bind` | دالة |
| `ستركتلج_تيبينج_بيندابل_لوجير_تري_ونبيند` | `structlog.typing.BindableLogger.try_unbind` | دالة |
| `ستركتلج_تيبينج_بيندابل_لوجير_جديد` | `structlog.typing.BindableLogger.new` | دالة |
| `ستركتلج_تيبينج_بيندابل_لوجير_ونبيند` | `structlog.typing.BindableLogger.unbind` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير` | `structlog.typing.FilteringBoundLogger` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اديبوج` | `structlog.typing.FilteringBoundLogger.adebug` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_استثناء` | `structlog.typing.FilteringBoundLogger.exception` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_افاتال` | `structlog.typing.FilteringBoundLogger.afatal` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اكريتيكال` | `structlog.typing.FilteringBoundLogger.acritical` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_الوج` | `structlog.typing.FilteringBoundLogger.alog` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_امسج` | `structlog.typing.FilteringBoundLogger.amsg` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اوارن` | `structlog.typing.FilteringBoundLogger.awarn` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اوارنينج` | `structlog.typing.FilteringBoundLogger.awarning` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ايرور` | `structlog.typing.FilteringBoundLogger.aerror` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ايكسيبتيون` | `structlog.typing.FilteringBoundLogger.aexception` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_بيند` | `structlog.typing.FilteringBoundLogger.bind` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_تري_ونبيند` | `structlog.typing.FilteringBoundLogger.try_unbind` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_جديد` | `structlog.typing.FilteringBoundLogger.new` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_جلب_يفيكتيف_ليفيل` | `structlog.typing.FilteringBoundLogger.get_effective_level` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_خطأ` | `structlog.typing.FilteringBoundLogger.error` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ديبوج` | `structlog.typing.FilteringBoundLogger.debug` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_سجل` | `structlog.typing.FilteringBoundLogger.log` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_فاتال` | `structlog.typing.FilteringBoundLogger.fatal` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_كريتيكال` | `structlog.typing.FilteringBoundLogger.critical` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_مسج` | `structlog.typing.FilteringBoundLogger.msg` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_معلومات` | `structlog.typing.FilteringBoundLogger.info` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_هل_ينابليد_فور` | `structlog.typing.FilteringBoundLogger.is_enabled_for` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_وارن` | `structlog.typing.FilteringBoundLogger.warn` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_وارنينج` | `structlog.typing.FilteringBoundLogger.warning` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ونبيند` | `structlog.typing.FilteringBoundLogger.unbind` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ير` | `structlog.typing.FilteringBoundLogger.err` | دالة |
| `ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ينفو` | `structlog.typing.FilteringBoundLogger.ainfo` | دالة |
| `ستركتلج_ثريدلوكال_اس_يموتابل` | `structlog.threadlocal.as_immutable` | دالة |
| `ستركتلج_ثريدلوكال_امسح_ثريدلوكال` | `structlog.threadlocal.clear_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_باوند_ثريدلوكال` | `structlog.threadlocal.bound_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_بيند_ثريدلوكال` | `structlog.threadlocal.bind_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_تمب_بيند` | `structlog.threadlocal.tmp_bind` | دالة |
| `ستركتلج_ثريدلوكال_جلب_ثريدلوكال` | `structlog.threadlocal.get_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_جلب_ميرجيد_ثريدلوكال` | `structlog.threadlocal.get_merged_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_ميرج_ثريدلوكال` | `structlog.threadlocal.merge_threadlocal` | دالة |
| `ستركتلج_ثريدلوكال_وراب_قاموس` | `structlog.threadlocal.wrap_dict` | دالة |
| `ستركتلج_ثريدلوكال_ونبيند_ثريدلوكال` | `structlog.threadlocal.unbind_threadlocal` | دالة |
| `ستركتلج_ديف_بلين_تراسيباك` | `structlog.dev.plain_traceback` | دالة |
| `ستركتلج_ديف_بيتير_تراسيباك` | `structlog.dev.better_traceback` | دالة |
| `ستركتلج_ديف_ريتش_تراسيباك_فورماتير` | `structlog.dev.RichTracebackFormatter` | دالة |
| `ستركتلج_ديف_سجل_ليفيل_كولومن_فورماتير` | `structlog.dev.LogLevelColumnFormatter` | دالة |
| `ستركتلج_ديف_ضبط_يكسك_معلومات` | `structlog.dev.set_exc_info` | دالة |
| `ستركتلج_ديف_كولومن` | `structlog.dev.Column` | دالة |
| `ستركتلج_ديف_كولومن_ستيليس` | `structlog.dev.ColumnStyles` | دالة |
| `ستركتلج_ديف_كولومن_فورماتير` | `structlog.dev.ColumnFormatter` | دالة |
| `ستركتلج_ديف_كونسول_رينديرير` | `structlog.dev.ConsoleRenderer` | دالة |
| `ستركتلج_ديف_كونسول_رينديرير_جلب_افتراضي_كولومن_ستيليس` | `structlog.dev.ConsoleRenderer.get_default_column_styles` | دالة |
| `ستركتلج_ديف_كونسول_رينديرير_جلب_افتراضي_ليفيل_ستيليس` | `structlog.dev.ConsoleRenderer.get_default_level_styles` | دالة |
| `ستركتلج_ديف_كونسول_رينديرير_جلب_اكتيف` | `structlog.dev.ConsoleRenderer.get_active` | دالة |
| `ستركتلج_ديف_مفتاح_قيمة_كولومن_فورماتير` | `structlog.dev.KeyValueColumnFormatter` | دالة |
| `ستركتلج_ستدليب_أضف_سجل_ليفيل_رقم` | `structlog.stdlib.add_log_level_number` | دالة |
| `ستركتلج_ستدليب_أضف_لوجير_اسم` | `structlog.stdlib.add_logger_name` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير` | `structlog.stdlib.AsyncBoundLogger` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_استثناء` | `structlog.stdlib.AsyncBoundLogger.exception` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_بيند` | `structlog.stdlib.AsyncBoundLogger.bind` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_تري_ونبيند` | `structlog.stdlib.AsyncBoundLogger.try_unbind` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_جديد` | `structlog.stdlib.AsyncBoundLogger.new` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_خطأ` | `structlog.stdlib.AsyncBoundLogger.error` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_ديبوج` | `structlog.stdlib.AsyncBoundLogger.debug` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_سجل` | `structlog.stdlib.AsyncBoundLogger.log` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_فاتال` | `structlog.stdlib.AsyncBoundLogger.fatal` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_كريتيكال` | `structlog.stdlib.AsyncBoundLogger.critical` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_معلومات` | `structlog.stdlib.AsyncBoundLogger.info` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_وارن` | `structlog.stdlib.AsyncBoundLogger.warn` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_وارنينج` | `structlog.stdlib.AsyncBoundLogger.warning` | دالة |
| `ستركتلج_ستدليب_اسينك_باوند_لوجير_ونبيند` | `structlog.stdlib.AsyncBoundLogger.unbind` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير` | `structlog.stdlib.BoundLogger` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_أضف_هاندلير` | `structlog.stdlib.BoundLogger.addHandler` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_احذف_هاندلير` | `structlog.stdlib.BoundLogger.removeHandler` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_اديبوج` | `structlog.stdlib.BoundLogger.adebug` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_استثناء` | `structlog.stdlib.BoundLogger.exception` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_استدعاء_هاندليرس` | `structlog.stdlib.BoundLogger.callHandlers` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_افاتال` | `structlog.stdlib.BoundLogger.afatal` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_اكريتيكال` | `structlog.stdlib.BoundLogger.acritical` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_الوج` | `structlog.stdlib.BoundLogger.alog` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_اوارنينج` | `structlog.stdlib.BoundLogger.awarning` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ايرور` | `structlog.stdlib.BoundLogger.aerror` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ايكسيبتيون` | `structlog.stdlib.BoundLogger.aexception` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_بيند` | `structlog.stdlib.BoundLogger.bind` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_تري_ونبيند` | `structlog.stdlib.BoundLogger.try_unbind` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_جد_كالير` | `structlog.stdlib.BoundLogger.findCaller` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_جديد` | `structlog.stdlib.BoundLogger.new` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_جلب_تشيلد` | `structlog.stdlib.BoundLogger.getChild` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_جلب_يفيكتيف_ليفيل` | `structlog.stdlib.BoundLogger.getEffectiveLevel` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_جلب_يفيكتيف_ليفيل_2` | `structlog.stdlib.BoundLogger.get_effective_level` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_خطأ` | `structlog.stdlib.BoundLogger.error` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ديبوج` | `structlog.stdlib.BoundLogger.debug` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_سجل` | `structlog.stdlib.BoundLogger.log` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ضبط_ليفيل` | `structlog.stdlib.BoundLogger.setLevel` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_فاتال` | `structlog.stdlib.BoundLogger.fatal` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_كريتيكال` | `structlog.stdlib.BoundLogger.critical` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ماك_ريكورد` | `structlog.stdlib.BoundLogger.makeRecord` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_معلومات` | `structlog.stdlib.BoundLogger.info` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_هاندل` | `structlog.stdlib.BoundLogger.handle` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_هل_ينابليد_فور` | `structlog.stdlib.BoundLogger.isEnabledFor` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_هل_ينابليد_فور_2` | `structlog.stdlib.BoundLogger.is_enabled_for` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_وارن` | `structlog.stdlib.BoundLogger.warn` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_وارنينج` | `structlog.stdlib.BoundLogger.warning` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ونبيند` | `structlog.stdlib.BoundLogger.unbind` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_يملك_هاندليرس` | `structlog.stdlib.BoundLogger.hasHandlers` | دالة |
| `ستركتلج_ستدليب_باوند_لوجير_ينفو` | `structlog.stdlib.BoundLogger.ainfo` | دالة |
| `ستركتلج_ستدليب_بروسيسور_فورماتير` | `structlog.stdlib.ProcessorFormatter` | دالة |
| `ستركتلج_ستدليب_بروسيسور_فورماتير_احذف_بروسيسورس_ميتا` | `structlog.stdlib.ProcessorFormatter.remove_processors_meta` | دالة |
| `ستركتلج_ستدليب_بروسيسور_فورماتير_فورمات` | `structlog.stdlib.ProcessorFormatter.format` | دالة |
| `ستركتلج_ستدليب_بروسيسور_فورماتير_وراب_فور_فورماتير` | `structlog.stdlib.ProcessorFormatter.wrap_for_formatter` | دالة |
| `ستركتلج_ستدليب_بوسيتيونال_ارجومينتس_فورماتير` | `structlog.stdlib.PositionalArgumentsFormatter` | دالة |
| `ستركتلج_ستدليب_جلب_لوجير` | `structlog.stdlib.get_logger` | دالة |
| `ستركتلج_ستدليب_ريكريت_ديفاولتس` | `structlog.stdlib.recreate_defaults` | دالة |
| `ستركتلج_ستدليب_ريندير_إلى_سجل_ارجس_اند_كوارجس` | `structlog.stdlib.render_to_log_args_and_kwargs` | دالة |
| `ستركتلج_ستدليب_ريندير_إلى_سجل_كوارجس` | `structlog.stdlib.render_to_log_kwargs` | دالة |
| `ستركتلج_ستدليب_صفّي_حسب_ليفيل` | `structlog.stdlib.filter_by_level` | دالة |
| `ستركتلج_ستدليب_لوجير_فاكتوري` | `structlog.stdlib.LoggerFactory` | دالة |
| `ستركتلج_ستدليب_يكسترا_ادير` | `structlog.stdlib.ExtraAdder` | دالة |
| `ستركتلج_كونتيكستفارس_امسح_كونتيكستفارس` | `structlog.contextvars.clear_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_باوند_كونتيكستفارس` | `structlog.contextvars.bound_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_بيند_كونتيكستفارس` | `structlog.contextvars.bind_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_جلب_كونتيكستفارس` | `structlog.contextvars.get_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_جلب_ميرجيد_كونتيكستفارس` | `structlog.contextvars.get_merged_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_ريسيت_كونتيكستفارس` | `structlog.contextvars.reset_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_ميرج_كونتيكستفارس` | `structlog.contextvars.merge_contextvars` | دالة |
| `ستركتلج_كونتيكستفارس_ونبيند_كونتيكستفارس` | `structlog.contextvars.unbind_contextvars` | دالة |
| `ستركتلج_يكسيبتيونس_أسقط_يفينت` | `structlog.exceptions.DropEvent` | دالة |
| `ستركتلج_يكسيبتيونس_مولتيبل_كونسول_رينديريرس_كونفيجوريد_خطأ` | `structlog.exceptions.MultipleConsoleRenderersConfiguredError` | دالة |
| `ستركتلج_يكسيبتيونس_نو_كونسول_رينديرير_كونفيجوريد_خطأ` | `structlog.exceptions.NoConsoleRendererConfiguredError` | دالة |
| `ستركتلج_تراسيباكس_MAX_فراميس` | `structlog.tracebacks.MAX_FRAMES` | ثابت |
| `ستركتلج_تراسيباكس_SHOW_لوكالس` | `structlog.tracebacks.SHOW_LOCALS` | ثابت |
| `ستركتلج_تراسيباكس_لوكالس_MAX_طول` | `structlog.tracebacks.LOCALS_MAX_LENGTH` | ثابت |
| `ستركتلج_تراسيباكس_لوكالس_MAX_نص` | `structlog.tracebacks.LOCALS_MAX_STRING` | ثابت |
| `ستركتلج_ديف_BLUE` | `structlog.dev.BLUE` | ثابت |
| `ستركتلج_ديف_CYAN` | `structlog.dev.CYAN` | ثابت |
| `ستركتلج_ديف_DIM` | `structlog.dev.DIM` | ثابت |
| `ستركتلج_ديف_GREEN` | `structlog.dev.GREEN` | ثابت |
| `ستركتلج_ديف_RED` | `structlog.dev.RED` | ثابت |
| `ستركتلج_ديف_RED_BACK` | `structlog.dev.RED_BACK` | ثابت |
| `ستركتلج_ديف_RESET_ALL` | `structlog.dev.RESET_ALL` | ثابت |
| `ستركتلج_ديف_بريغت` | `structlog.dev.BRIGHT` | ثابت |
| `ستركتلج_ديف_ماجينتا` | `structlog.dev.MAGENTA` | ثابت |
| `ستركتلج_ديف_يلو` | `structlog.dev.YELLOW` | ثابت |
| `ستركتلج_كونتيكستفارس_ستروكتلوج_KEY_بريفيكس` | `structlog.contextvars.STRUCTLOG_KEY_PREFIX` | ثابت |
| `ستركتلج_كونتيكستفارس_ستروكتلوج_KEY_بريفيكس_LEN` | `structlog.contextvars.STRUCTLOG_KEY_PREFIX_LEN` | ثابت |
