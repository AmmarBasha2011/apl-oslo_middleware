"""مولّد تلقائياً — مكتبة oslo_middleware لـ APL.

مكتبة oslo_middleware للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_middleware، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_MIDDLEWARE_FUNCS = {
    "وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار": "oslo_middleware.base.ConfigurableMiddleware",
    "وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_بروسيس_ريسبونس": "oslo_middleware.base.ConfigurableMiddleware.process_response",
    "وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_بروسيس_ريكويست": "oslo_middleware.base.ConfigurableMiddleware.process_request",
    "وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_فاكتوري": "oslo_middleware.base.ConfigurableMiddleware.factory",
    "وسلو_ميدليوار_أساس_ميدليوار": "oslo_middleware.base.Middleware",
    "وسلو_ميدليوار_أساس_ميدليوار_فاكتوري": "oslo_middleware.base.Middleware.factory",
    "وسلو_ميدليوار_أساس_نو_كونتينت_نوع_ريسبونس": "oslo_middleware.base.NoContentTypeResponse",
    "وسلو_ميدليوار_أساس_نو_كونتينت_نوع_ريكويست": "oslo_middleware.base.NoContentTypeRequest",
    "وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار": "oslo_middleware.stats.StatsMiddleware",
    "وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_دوت_فروم_فيرسيون": "oslo_middleware.stats.StatsMiddleware.strip_dot_from_version",
    "وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_شورت_ويد": "oslo_middleware.stats.StatsMiddleware.strip_short_uuid",
    "وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_ويد": "oslo_middleware.stats.StatsMiddleware.strip_uuid",
    "وسلو_ميدليوار_باسيك_اوث_اوث_ينتري": "oslo_middleware.basic_auth.AuthEntry",
    "وسلو_ميدليوار_باسيك_اوث_اوث_ينتري_2": "oslo_middleware.basic_auth.auth_entry",
    "وسلو_ميدليوار_باسيك_اوث_اوثينتيكات": "oslo_middleware.basic_auth.authenticate",
    "وسلو_ميدليوار_باسيك_اوث_بارس_توكين": "oslo_middleware.basic_auth.parse_token",
    "وسلو_ميدليوار_باسيك_اوث_بارس_هيدير": "oslo_middleware.basic_auth.parse_header",
    "وسلو_ميدليوار_باسيك_اوث_بارس_ينتري": "oslo_middleware.basic_auth.parse_entry",
    "وسلو_ميدليوار_باسيك_اوث_باسيك_اوث_ميدليوار": "oslo_middleware.basic_auth.BasicAuthMiddleware",
    "وسلو_ميدليوار_باسيك_اوث_باسيك_اوث_ميدليوار_فورمات_استثناء": "oslo_middleware.basic_auth.BasicAuthMiddleware.format_exception",
    "وسلو_ميدليوار_باسيك_اوث_فاليدات_اوث_ملف": "oslo_middleware.basic_auth.validate_auth_file",
    "وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار": "oslo_middleware.tracing.TracingMiddleware",
    "وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار_بروسيس_ريسبونس": "oslo_middleware.tracing.TracingMiddleware.process_response",
    "وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار_بروسيس_ريكويست": "oslo_middleware.tracing.TracingMiddleware.process_request",
    "وسلو_ميدليوار_تراسينج_شوتدون_تراسينج": "oslo_middleware.tracing.shutdown_tracing",
    "وسلو_ميدليوار_تراسينج_ضبط_ديفاولتس": "oslo_middleware.tracing.set_defaults",
    "وسلو_ميدليوار_تراسينج_ينيت_تراسينج": "oslo_middleware.tracing.init_tracing",
    "وسلو_ميدليوار_ديبوج_ديبوج": "oslo_middleware.debug.Debug",
    "وسلو_ميدليوار_ديبوج_ديبوج_برينت_جينيراتور": "oslo_middleware.debug.Debug.print_generator",
    "وسلو_ميدليوار_ريكويست_يد_ريكويست_يد": "oslo_middleware.request_id.RequestId",
    "وسلو_ميدليوار_ريكويست_يد_ريكويست_يد_ضبط_جلوبال_ريق_يد": "oslo_middleware.request_id.RequestId.set_global_req_id",
    "وسلو_ميدليوار_سيزيليميت_ريكويست_بودي_حجم_ليميتير": "oslo_middleware.sizelimit.RequestBodySizeLimiter",
    "وسلو_ميدليوار_سيزيليميت_ليميتينج_ريدير": "oslo_middleware.sizelimit.LimitingReader",
    "وسلو_ميدليوار_سيزيليميت_ليميتينج_ريدير_اقرأ": "oslo_middleware.sizelimit.LimitingReader.read",
    "وسلو_ميدليوار_كاتش_يرورس_كاتش_يرورس": "oslo_middleware.catch_errors.CatchErrors",
    "وسلو_ميدليوار_كورس_CORS": "oslo_middleware.cors.CORS",
    "وسلو_ميدليوار_كورس_CORS_أضف_وريجين": "oslo_middleware.cors.CORS.add_origin",
    "وسلو_ميدليوار_كورس_CORS_بروسيس_ريسبونس": "oslo_middleware.cors.CORS.process_response",
    "وسلو_ميدليوار_كورس_CORS_فاكتوري": "oslo_middleware.cors.CORS.factory",
    "وسلو_ميدليوار_كورس_الويد_وريجين": "oslo_middleware.cors.AllowedOrigin",
    "وسلو_ميدليوار_كورس_ضبط_ديفاولتس": "oslo_middleware.cors.set_defaults",
    "وسلو_ميدليوار_كورس_ينفاليد_وريجين_خطأ": "oslo_middleware.cors.InvalidOriginError",
    "وسلو_ميدليوار_كوريلاتيون_يد_كوريلاتيون_يد": "oslo_middleware.correlation_id.CorrelationId",
    "وسلو_ميدليوار_كوريلاتيون_يد_كوريلاتيون_يد_بروسيس_ريكويست": "oslo_middleware.correlation_id.CorrelationId.process_request",
    "وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_HTTP_بروكسي_إلى_WSGI": "oslo_middleware.http_proxy_to_wsgi.HTTPProxyToWSGI",
    "وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_HTTP_بروكسي_إلى_WSGI_بروسيس_ريكويست": "oslo_middleware.http_proxy_to_wsgi.HTTPProxyToWSGI.process_request",
    "وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_أساس_يكستينسيون": "oslo_middleware.healthcheck.pluginbase.HealthcheckBaseExtension",
    "وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_أساس_يكستينسيون_هيلثتشيك": "oslo_middleware.healthcheck.pluginbase.HealthcheckBaseExtension.healthcheck",
    "وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_نتيجة": "oslo_middleware.healthcheck.pluginbase.HealthcheckResult",
    "وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_فيليس_بورتس_هيلثتشيك": "oslo_middleware.healthcheck.disable_by_file.DisableByFilesPortsHealthcheck",
    "وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_فيليس_بورتس_هيلثتشيك_هيلثتشيك": "oslo_middleware.healthcheck.disable_by_file.DisableByFilesPortsHealthcheck.healthcheck",
    "وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_ملف_هيلثتشيك": "oslo_middleware.healthcheck.disable_by_file.DisableByFileHealthcheck",
    "وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_ملف_هيلثتشيك_هيلثتشيك": "oslo_middleware.healthcheck.disable_by_file.DisableByFileHealthcheck.healthcheck",
    "وسلو_ميدليوار_هيلثتشيك_ريسون": "oslo_middleware.healthcheck.Reason",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك": "oslo_middleware.healthcheck.Healthcheck",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_اب_فاكتوري": "oslo_middleware.healthcheck.Healthcheck.app_factory",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_بروسيس_ريكويست": "oslo_middleware.healthcheck.Healthcheck.process_request",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_فاكتوري": "oslo_middleware.healthcheck.Healthcheck.factory",
    "وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_ينابل_حسب_فيليس_هيلثتشيك": "oslo_middleware.healthcheck.enable_by_files.EnableByFilesHealthcheck",
    "وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_ينابل_حسب_فيليس_هيلثتشيك_هيلثتشيك": "oslo_middleware.healthcheck.enable_by_files.EnableByFilesHealthcheck.healthcheck",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس": "oslo_middleware.opts.list_opts",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_باسيك_اوث": "oslo_middleware.opts.list_opts_basic_auth",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_تراسينج": "oslo_middleware.opts.list_opts_tracing",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_سيزيليميت": "oslo_middleware.opts.list_opts_sizelimit",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_كورس": "oslo_middleware.opts.list_opts_cors",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_هتب_بروكسي_إلى_وسجي": "oslo_middleware.opts.list_opts_http_proxy_to_wsgi",
    "وسلو_ميدليوار_وبتس_قائمة_وبتس_هيلثتشيك": "oslo_middleware.opts.list_opts_healthcheck",
    "وسلو_ميدليوار_يكسيبتيونس_إعداد_ينفاليد": "oslo_middleware.exceptions.ConfigInvalid",
}

OSLO_MIDDLEWARE_CONSTS = {
    "وسلو_ميدليوار_أساس_TYPE_تشيكينج": "oslo_middleware.base.TYPE_CHECKING",
    "وسلو_ميدليوار_إحصاءات_TYPE_تشيكينج": "oslo_middleware.stats.TYPE_CHECKING",
    "وسلو_ميدليوار_باسيك_اوث_TYPE_تشيكينج": "oslo_middleware.basic_auth.TYPE_CHECKING",
    "وسلو_ميدليوار_تراسينج_TYPE_تشيكينج": "oslo_middleware.tracing.TYPE_CHECKING",
    "وسلو_ميدليوار_ريكويست_يد_ENV_ريكويست_ID": "oslo_middleware.request_id.ENV_REQUEST_ID",
    "وسلو_ميدليوار_ريكويست_يد_HTTP_RESP_هيدير_ريكويست_ID": "oslo_middleware.request_id.HTTP_RESP_HEADER_REQUEST_ID",
    "وسلو_ميدليوار_ريكويست_يد_ID_فورمات": "oslo_middleware.request_id.ID_FORMAT",
    "وسلو_ميدليوار_ريكويست_يد_TYPE_تشيكينج": "oslo_middleware.request_id.TYPE_CHECKING",
    "وسلو_ميدليوار_ريكويست_يد_جلوبال_REQ_ID": "oslo_middleware.request_id.GLOBAL_REQ_ID",
    "وسلو_ميدليوار_ريكويست_يد_ينباوند_هيدير": "oslo_middleware.request_id.INBOUND_HEADER",
    "وسلو_ميدليوار_سيزيليميت_TYPE_تشيكينج": "oslo_middleware.sizelimit.TYPE_CHECKING",
    "وسلو_ميدليوار_كورس_TYPE_تشيكينج": "oslo_middleware.cors.TYPE_CHECKING",
    "وسلو_ميدليوار_كوريلاتيون_يد_TYPE_تشيكينج": "oslo_middleware.correlation_id.TYPE_CHECKING",
    "وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_TYPE_تشيكينج": "oslo_middleware.http_proxy_to_wsgi.TYPE_CHECKING",
    "وسلو_ميدليوار_هيلثتشيك_TYPE_تشيكينج": "oslo_middleware.healthcheck.TYPE_CHECKING",
    "وسلو_ميدليوار_هيلثتشيك_بلوجينباس_TYPE_تشيكينج": "oslo_middleware.healthcheck.pluginbase.TYPE_CHECKING",
    "وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_TYPE_تشيكينج": "oslo_middleware.healthcheck.disable_by_file.TYPE_CHECKING",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_HTML_ريسبونس_تيمبلات": "oslo_middleware.healthcheck.Healthcheck.HTML_RESPONSE_TEMPLATE",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_PLAIN_ريسبونس_تيمبلات": "oslo_middleware.healthcheck.Healthcheck.PLAIN_RESPONSE_TEMPLATE",
    "وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_ناميسباك": "oslo_middleware.healthcheck.Healthcheck.NAMESPACE",
    "وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_TYPE_تشيكينج": "oslo_middleware.healthcheck.enable_by_files.TYPE_CHECKING",
    "وسلو_ميدليوار_وبتس_TYPE_تشيكينج": "oslo_middleware.opts.TYPE_CHECKING",
}

IMPORT_MODULES = ['oslo_middleware', 'oslo_middleware.base', 'oslo_middleware.basic_auth', 'oslo_middleware.catch_errors', 'oslo_middleware.correlation_id', 'oslo_middleware.cors', 'oslo_middleware.debug', 'oslo_middleware.exceptions', 'oslo_middleware.healthcheck', 'oslo_middleware.healthcheck.disable_by_file', 'oslo_middleware.healthcheck.enable_by_files', 'oslo_middleware.healthcheck.pluginbase', 'oslo_middleware.http_proxy_to_wsgi', 'oslo_middleware.opts', 'oslo_middleware.request_id', 'oslo_middleware.sizelimit', 'oslo_middleware.stats', 'oslo_middleware.tracing']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_middleware)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_MIDDLEWARE_HELP = [
    "# oslo_middleware - مكتبة oslo_middleware للغة APL",
]

_OSLO_MIDDLEWARE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_middleware_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_MIDDLEWARE_CONSTS:
        return OSLO_MIDDLEWARE_CONSTS[word]
    if word in OSLO_MIDDLEWARE_FUNCS:
        return OSLO_MIDDLEWARE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_MIDDLEWARE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_MIDDLEWARE_TOKEN.sub(_oslo_middleware_replace, text)
