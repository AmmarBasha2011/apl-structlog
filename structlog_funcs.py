"""مولّد تلقائياً — مكتبة structlog لـ APL.

تسجيل سجلات مهيكلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية structlog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRUCTLOG_FUNCS = {
    "ستركتلج_بروسيسورس_JSON_رينديرير": "structlog.processors.JSONRenderer",
    "ستركتلج_بروسيسورس_استثناء_بريتي_برينتير": "structlog.processors.ExceptionPrettyPrinter",
    "ستركتلج_بروسيسورس_استثناء_رينديرير": "structlog.processors.ExceptionRenderer",
    "ستركتلج_بروسيسورس_ستاك_معلومات_رينديرير": "structlog.processors.StackInfoRenderer",
    "ستركتلج_بروسيسورس_كالسيت_باراميتير": "structlog.processors.CallsiteParameter",
    "ستركتلج_بروسيسورس_كالسيت_باراميتير_ادير": "structlog.processors.CallsiteParameterAdder",
    "ستركتلج_بروسيسورس_لوجفمت_رينديرير": "structlog.processors.LogfmtRenderer",
    "ستركتلج_بروسيسورس_مفتاح_قيمة_رينديرير": "structlog.processors.KeyValueRenderer",
    "ستركتلج_بروسيسورس_ميب_وقت_ستامبير": "structlog.processors.MaybeTimeStamper",
    "ستركتلج_بروسيسورس_وقت_ستامبير": "structlog.processors.TimeStamper",
    "ستركتلج_بروسيسورس_ونيكود_ديكودير": "structlog.processors.UnicodeDecoder",
    "ستركتلج_بروسيسورس_ونيكود_ينكودير": "structlog.processors.UnicodeEncoder",
    "ستركتلج_بروسيسورس_يفينت_رينامير": "structlog.processors.EventRenamer",
    "ستركتلج_تراسيباكس_إلى_ريبر": "structlog.tracebacks.to_repr",
    "ستركتلج_تراسيباكس_استثناء_قاموس_ترانسفورمير": "structlog.tracebacks.ExceptionDictTransformer",
    "ستركتلج_تراسيباكس_تراك": "structlog.tracebacks.Trace",
    "ستركتلج_تراسيباكس_ساف_نص": "structlog.tracebacks.safe_str",
    "ستركتلج_تراسيباكس_ستاك": "structlog.tracebacks.Stack",
    "ستركتلج_تراسيباكس_سينتاكس_خطأ": "structlog.tracebacks.SyntaxError_",
    "ستركتلج_تراسيباكس_فرام": "structlog.tracebacks.Frame",
    "ستركتلج_تراسيباكس_يكستراكت": "structlog.tracebacks.extract",
    "ستركتلج_تويستيد_JSON_رينديرير": "structlog.twisted.JSONRenderer",
    "ستركتلج_تويستيد_JSON_سجل_وبسيرفير_غلاف": "structlog.twisted.JSONLogObserverWrapper",
    "ستركتلج_تويستيد_باوند_لوجير": "structlog.twisted.BoundLogger",
    "ستركتلج_تويستيد_باوند_لوجير_مسج": "structlog.twisted.BoundLogger.msg",
    "ستركتلج_تويستيد_باوند_لوجير_ير": "structlog.twisted.BoundLogger.err",
    "ستركتلج_تويستيد_بلين_JSON_ستد_اوت_لوجير": "structlog.twisted.plainJSONStdOutLogger",
    "ستركتلج_تويستيد_بلين_ملف_سجل_وبسيرفير": "structlog.twisted.PlainFileLogObserver",
    "ستركتلج_تويستيد_ريبر_غلاف": "structlog.twisted.ReprWrapper",
    "ستركتلج_تويستيد_لوجير_فاكتوري": "structlog.twisted.LoggerFactory",
    "ستركتلج_تويستيد_يفينت_ادابتير": "structlog.twisted.EventAdapter",
    "ستركتلج_تيبينج_استثناء_ترانسفورمير": "structlog.typing.ExceptionTransformer",
    "ستركتلج_تيبينج_بيندابل_لوجير": "structlog.typing.BindableLogger",
    "ستركتلج_تيبينج_بيندابل_لوجير_بيند": "structlog.typing.BindableLogger.bind",
    "ستركتلج_تيبينج_بيندابل_لوجير_تري_ونبيند": "structlog.typing.BindableLogger.try_unbind",
    "ستركتلج_تيبينج_بيندابل_لوجير_جديد": "structlog.typing.BindableLogger.new",
    "ستركتلج_تيبينج_بيندابل_لوجير_ونبيند": "structlog.typing.BindableLogger.unbind",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير": "structlog.typing.FilteringBoundLogger",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اديبوج": "structlog.typing.FilteringBoundLogger.adebug",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_استثناء": "structlog.typing.FilteringBoundLogger.exception",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_افاتال": "structlog.typing.FilteringBoundLogger.afatal",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اكريتيكال": "structlog.typing.FilteringBoundLogger.acritical",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_الوج": "structlog.typing.FilteringBoundLogger.alog",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_امسج": "structlog.typing.FilteringBoundLogger.amsg",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اوارن": "structlog.typing.FilteringBoundLogger.awarn",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_اوارنينج": "structlog.typing.FilteringBoundLogger.awarning",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ايرور": "structlog.typing.FilteringBoundLogger.aerror",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ايكسيبتيون": "structlog.typing.FilteringBoundLogger.aexception",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_بيند": "structlog.typing.FilteringBoundLogger.bind",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_تري_ونبيند": "structlog.typing.FilteringBoundLogger.try_unbind",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_جديد": "structlog.typing.FilteringBoundLogger.new",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_جلب_يفيكتيف_ليفيل": "structlog.typing.FilteringBoundLogger.get_effective_level",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_خطأ": "structlog.typing.FilteringBoundLogger.error",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ديبوج": "structlog.typing.FilteringBoundLogger.debug",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_سجل": "structlog.typing.FilteringBoundLogger.log",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_فاتال": "structlog.typing.FilteringBoundLogger.fatal",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_كريتيكال": "structlog.typing.FilteringBoundLogger.critical",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_مسج": "structlog.typing.FilteringBoundLogger.msg",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_معلومات": "structlog.typing.FilteringBoundLogger.info",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_هل_ينابليد_فور": "structlog.typing.FilteringBoundLogger.is_enabled_for",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_وارن": "structlog.typing.FilteringBoundLogger.warn",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_وارنينج": "structlog.typing.FilteringBoundLogger.warning",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ونبيند": "structlog.typing.FilteringBoundLogger.unbind",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ير": "structlog.typing.FilteringBoundLogger.err",
    "ستركتلج_تيبينج_فيلتيرينج_باوند_لوجير_ينفو": "structlog.typing.FilteringBoundLogger.ainfo",
    "ستركتلج_ثريدلوكال_اس_يموتابل": "structlog.threadlocal.as_immutable",
    "ستركتلج_ثريدلوكال_امسح_ثريدلوكال": "structlog.threadlocal.clear_threadlocal",
    "ستركتلج_ثريدلوكال_باوند_ثريدلوكال": "structlog.threadlocal.bound_threadlocal",
    "ستركتلج_ثريدلوكال_بيند_ثريدلوكال": "structlog.threadlocal.bind_threadlocal",
    "ستركتلج_ثريدلوكال_تمب_بيند": "structlog.threadlocal.tmp_bind",
    "ستركتلج_ثريدلوكال_جلب_ثريدلوكال": "structlog.threadlocal.get_threadlocal",
    "ستركتلج_ثريدلوكال_جلب_ميرجيد_ثريدلوكال": "structlog.threadlocal.get_merged_threadlocal",
    "ستركتلج_ثريدلوكال_ميرج_ثريدلوكال": "structlog.threadlocal.merge_threadlocal",
    "ستركتلج_ثريدلوكال_وراب_قاموس": "structlog.threadlocal.wrap_dict",
    "ستركتلج_ثريدلوكال_ونبيند_ثريدلوكال": "structlog.threadlocal.unbind_threadlocal",
    "ستركتلج_ديف_بلين_تراسيباك": "structlog.dev.plain_traceback",
    "ستركتلج_ديف_بيتير_تراسيباك": "structlog.dev.better_traceback",
    "ستركتلج_ديف_ريتش_تراسيباك_فورماتير": "structlog.dev.RichTracebackFormatter",
    "ستركتلج_ديف_سجل_ليفيل_كولومن_فورماتير": "structlog.dev.LogLevelColumnFormatter",
    "ستركتلج_ديف_ضبط_يكسك_معلومات": "structlog.dev.set_exc_info",
    "ستركتلج_ديف_كولومن": "structlog.dev.Column",
    "ستركتلج_ديف_كولومن_ستيليس": "structlog.dev.ColumnStyles",
    "ستركتلج_ديف_كولومن_فورماتير": "structlog.dev.ColumnFormatter",
    "ستركتلج_ديف_كونسول_رينديرير": "structlog.dev.ConsoleRenderer",
    "ستركتلج_ديف_كونسول_رينديرير_جلب_افتراضي_كولومن_ستيليس": "structlog.dev.ConsoleRenderer.get_default_column_styles",
    "ستركتلج_ديف_كونسول_رينديرير_جلب_افتراضي_ليفيل_ستيليس": "structlog.dev.ConsoleRenderer.get_default_level_styles",
    "ستركتلج_ديف_كونسول_رينديرير_جلب_اكتيف": "structlog.dev.ConsoleRenderer.get_active",
    "ستركتلج_ديف_مفتاح_قيمة_كولومن_فورماتير": "structlog.dev.KeyValueColumnFormatter",
    "ستركتلج_ستدليب_أضف_سجل_ليفيل_رقم": "structlog.stdlib.add_log_level_number",
    "ستركتلج_ستدليب_أضف_لوجير_اسم": "structlog.stdlib.add_logger_name",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير": "structlog.stdlib.AsyncBoundLogger",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_استثناء": "structlog.stdlib.AsyncBoundLogger.exception",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_بيند": "structlog.stdlib.AsyncBoundLogger.bind",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_تري_ونبيند": "structlog.stdlib.AsyncBoundLogger.try_unbind",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_جديد": "structlog.stdlib.AsyncBoundLogger.new",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_خطأ": "structlog.stdlib.AsyncBoundLogger.error",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_ديبوج": "structlog.stdlib.AsyncBoundLogger.debug",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_سجل": "structlog.stdlib.AsyncBoundLogger.log",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_فاتال": "structlog.stdlib.AsyncBoundLogger.fatal",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_كريتيكال": "structlog.stdlib.AsyncBoundLogger.critical",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_معلومات": "structlog.stdlib.AsyncBoundLogger.info",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_وارن": "structlog.stdlib.AsyncBoundLogger.warn",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_وارنينج": "structlog.stdlib.AsyncBoundLogger.warning",
    "ستركتلج_ستدليب_اسينك_باوند_لوجير_ونبيند": "structlog.stdlib.AsyncBoundLogger.unbind",
    "ستركتلج_ستدليب_باوند_لوجير": "structlog.stdlib.BoundLogger",
    "ستركتلج_ستدليب_باوند_لوجير_أضف_هاندلير": "structlog.stdlib.BoundLogger.addHandler",
    "ستركتلج_ستدليب_باوند_لوجير_احذف_هاندلير": "structlog.stdlib.BoundLogger.removeHandler",
    "ستركتلج_ستدليب_باوند_لوجير_اديبوج": "structlog.stdlib.BoundLogger.adebug",
    "ستركتلج_ستدليب_باوند_لوجير_استثناء": "structlog.stdlib.BoundLogger.exception",
    "ستركتلج_ستدليب_باوند_لوجير_استدعاء_هاندليرس": "structlog.stdlib.BoundLogger.callHandlers",
    "ستركتلج_ستدليب_باوند_لوجير_افاتال": "structlog.stdlib.BoundLogger.afatal",
    "ستركتلج_ستدليب_باوند_لوجير_اكريتيكال": "structlog.stdlib.BoundLogger.acritical",
    "ستركتلج_ستدليب_باوند_لوجير_الوج": "structlog.stdlib.BoundLogger.alog",
    "ستركتلج_ستدليب_باوند_لوجير_اوارنينج": "structlog.stdlib.BoundLogger.awarning",
    "ستركتلج_ستدليب_باوند_لوجير_ايرور": "structlog.stdlib.BoundLogger.aerror",
    "ستركتلج_ستدليب_باوند_لوجير_ايكسيبتيون": "structlog.stdlib.BoundLogger.aexception",
    "ستركتلج_ستدليب_باوند_لوجير_بيند": "structlog.stdlib.BoundLogger.bind",
    "ستركتلج_ستدليب_باوند_لوجير_تري_ونبيند": "structlog.stdlib.BoundLogger.try_unbind",
    "ستركتلج_ستدليب_باوند_لوجير_جد_كالير": "structlog.stdlib.BoundLogger.findCaller",
    "ستركتلج_ستدليب_باوند_لوجير_جديد": "structlog.stdlib.BoundLogger.new",
    "ستركتلج_ستدليب_باوند_لوجير_جلب_تشيلد": "structlog.stdlib.BoundLogger.getChild",
    "ستركتلج_ستدليب_باوند_لوجير_جلب_يفيكتيف_ليفيل": "structlog.stdlib.BoundLogger.getEffectiveLevel",
    "ستركتلج_ستدليب_باوند_لوجير_جلب_يفيكتيف_ليفيل_2": "structlog.stdlib.BoundLogger.get_effective_level",
    "ستركتلج_ستدليب_باوند_لوجير_خطأ": "structlog.stdlib.BoundLogger.error",
    "ستركتلج_ستدليب_باوند_لوجير_ديبوج": "structlog.stdlib.BoundLogger.debug",
    "ستركتلج_ستدليب_باوند_لوجير_سجل": "structlog.stdlib.BoundLogger.log",
    "ستركتلج_ستدليب_باوند_لوجير_ضبط_ليفيل": "structlog.stdlib.BoundLogger.setLevel",
    "ستركتلج_ستدليب_باوند_لوجير_فاتال": "structlog.stdlib.BoundLogger.fatal",
    "ستركتلج_ستدليب_باوند_لوجير_كريتيكال": "structlog.stdlib.BoundLogger.critical",
    "ستركتلج_ستدليب_باوند_لوجير_ماك_ريكورد": "structlog.stdlib.BoundLogger.makeRecord",
    "ستركتلج_ستدليب_باوند_لوجير_معلومات": "structlog.stdlib.BoundLogger.info",
    "ستركتلج_ستدليب_باوند_لوجير_هاندل": "structlog.stdlib.BoundLogger.handle",
    "ستركتلج_ستدليب_باوند_لوجير_هل_ينابليد_فور": "structlog.stdlib.BoundLogger.isEnabledFor",
    "ستركتلج_ستدليب_باوند_لوجير_هل_ينابليد_فور_2": "structlog.stdlib.BoundLogger.is_enabled_for",
    "ستركتلج_ستدليب_باوند_لوجير_وارن": "structlog.stdlib.BoundLogger.warn",
    "ستركتلج_ستدليب_باوند_لوجير_وارنينج": "structlog.stdlib.BoundLogger.warning",
    "ستركتلج_ستدليب_باوند_لوجير_ونبيند": "structlog.stdlib.BoundLogger.unbind",
    "ستركتلج_ستدليب_باوند_لوجير_يملك_هاندليرس": "structlog.stdlib.BoundLogger.hasHandlers",
    "ستركتلج_ستدليب_باوند_لوجير_ينفو": "structlog.stdlib.BoundLogger.ainfo",
    "ستركتلج_ستدليب_بروسيسور_فورماتير": "structlog.stdlib.ProcessorFormatter",
    "ستركتلج_ستدليب_بروسيسور_فورماتير_احذف_بروسيسورس_ميتا": "structlog.stdlib.ProcessorFormatter.remove_processors_meta",
    "ستركتلج_ستدليب_بروسيسور_فورماتير_فورمات": "structlog.stdlib.ProcessorFormatter.format",
    "ستركتلج_ستدليب_بروسيسور_فورماتير_وراب_فور_فورماتير": "structlog.stdlib.ProcessorFormatter.wrap_for_formatter",
    "ستركتلج_ستدليب_بوسيتيونال_ارجومينتس_فورماتير": "structlog.stdlib.PositionalArgumentsFormatter",
    "ستركتلج_ستدليب_جلب_لوجير": "structlog.stdlib.get_logger",
    "ستركتلج_ستدليب_ريكريت_ديفاولتس": "structlog.stdlib.recreate_defaults",
    "ستركتلج_ستدليب_ريندير_إلى_سجل_ارجس_اند_كوارجس": "structlog.stdlib.render_to_log_args_and_kwargs",
    "ستركتلج_ستدليب_ريندير_إلى_سجل_كوارجس": "structlog.stdlib.render_to_log_kwargs",
    "ستركتلج_ستدليب_صفّي_حسب_ليفيل": "structlog.stdlib.filter_by_level",
    "ستركتلج_ستدليب_لوجير_فاكتوري": "structlog.stdlib.LoggerFactory",
    "ستركتلج_ستدليب_يكسترا_ادير": "structlog.stdlib.ExtraAdder",
    "ستركتلج_كونتيكستفارس_امسح_كونتيكستفارس": "structlog.contextvars.clear_contextvars",
    "ستركتلج_كونتيكستفارس_باوند_كونتيكستفارس": "structlog.contextvars.bound_contextvars",
    "ستركتلج_كونتيكستفارس_بيند_كونتيكستفارس": "structlog.contextvars.bind_contextvars",
    "ستركتلج_كونتيكستفارس_جلب_كونتيكستفارس": "structlog.contextvars.get_contextvars",
    "ستركتلج_كونتيكستفارس_جلب_ميرجيد_كونتيكستفارس": "structlog.contextvars.get_merged_contextvars",
    "ستركتلج_كونتيكستفارس_ريسيت_كونتيكستفارس": "structlog.contextvars.reset_contextvars",
    "ستركتلج_كونتيكستفارس_ميرج_كونتيكستفارس": "structlog.contextvars.merge_contextvars",
    "ستركتلج_كونتيكستفارس_ونبيند_كونتيكستفارس": "structlog.contextvars.unbind_contextvars",
    "ستركتلج_يكسيبتيونس_أسقط_يفينت": "structlog.exceptions.DropEvent",
    "ستركتلج_يكسيبتيونس_مولتيبل_كونسول_رينديريرس_كونفيجوريد_خطأ": "structlog.exceptions.MultipleConsoleRenderersConfiguredError",
    "ستركتلج_يكسيبتيونس_نو_كونسول_رينديرير_كونفيجوريد_خطأ": "structlog.exceptions.NoConsoleRendererConfiguredError",
}

STRUCTLOG_CONSTS = {
    "ستركتلج_تراسيباكس_MAX_فراميس": "structlog.tracebacks.MAX_FRAMES",
    "ستركتلج_تراسيباكس_SHOW_لوكالس": "structlog.tracebacks.SHOW_LOCALS",
    "ستركتلج_تراسيباكس_لوكالس_MAX_طول": "structlog.tracebacks.LOCALS_MAX_LENGTH",
    "ستركتلج_تراسيباكس_لوكالس_MAX_نص": "structlog.tracebacks.LOCALS_MAX_STRING",
    "ستركتلج_ديف_BLUE": "structlog.dev.BLUE",
    "ستركتلج_ديف_CYAN": "structlog.dev.CYAN",
    "ستركتلج_ديف_DIM": "structlog.dev.DIM",
    "ستركتلج_ديف_GREEN": "structlog.dev.GREEN",
    "ستركتلج_ديف_RED": "structlog.dev.RED",
    "ستركتلج_ديف_RED_BACK": "structlog.dev.RED_BACK",
    "ستركتلج_ديف_RESET_ALL": "structlog.dev.RESET_ALL",
    "ستركتلج_ديف_بريغت": "structlog.dev.BRIGHT",
    "ستركتلج_ديف_ماجينتا": "structlog.dev.MAGENTA",
    "ستركتلج_ديف_يلو": "structlog.dev.YELLOW",
    "ستركتلج_كونتيكستفارس_ستروكتلوج_KEY_بريفيكس": "structlog.contextvars.STRUCTLOG_KEY_PREFIX",
    "ستركتلج_كونتيكستفارس_ستروكتلوج_KEY_بريفيكس_LEN": "structlog.contextvars.STRUCTLOG_KEY_PREFIX_LEN",
}

IMPORT_MODULES = ['structlog', 'structlog.contextvars', 'structlog.dev', 'structlog.exceptions', 'structlog.processors', 'structlog.stdlib', 'structlog.threadlocal', 'structlog.tracebacks', 'structlog.twisted', 'structlog.typing']
IMPORT_CHECK = r"(?<![\w.])(?:structlog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRUCTLOG_HELP = [
    "# structlog - تسجيل سجلات مهيكلة",
]

_STRUCTLOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _structlog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRUCTLOG_CONSTS:
        return STRUCTLOG_CONSTS[word]
    if word in STRUCTLOG_FUNCS:
        return STRUCTLOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRUCTLOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRUCTLOG_TOKEN.sub(_structlog_replace, text)
