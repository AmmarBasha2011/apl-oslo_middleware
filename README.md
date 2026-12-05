# مكتبة oslo_middleware للغة APL

مكتبة oslo_middleware للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oslo_middleware`.

## التثبيت

```
عمار مكتبة تحميل oslo_middleware
```

أو من داخل مشروعك:

```apl
استورد oslo_middleware
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oslo_middleware`، فلازم تكون متسطبة:

```
pip install oslo.middleware
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 68، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار` | `oslo_middleware.base.ConfigurableMiddleware` | دالة |
| `وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_بروسيس_ريسبونس` | `oslo_middleware.base.ConfigurableMiddleware.process_response` | دالة |
| `وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_بروسيس_ريكويست` | `oslo_middleware.base.ConfigurableMiddleware.process_request` | دالة |
| `وسلو_ميدليوار_أساس_كونفيجورابل_ميدليوار_فاكتوري` | `oslo_middleware.base.ConfigurableMiddleware.factory` | دالة |
| `وسلو_ميدليوار_أساس_ميدليوار` | `oslo_middleware.base.Middleware` | دالة |
| `وسلو_ميدليوار_أساس_ميدليوار_فاكتوري` | `oslo_middleware.base.Middleware.factory` | دالة |
| `وسلو_ميدليوار_أساس_نو_كونتينت_نوع_ريسبونس` | `oslo_middleware.base.NoContentTypeResponse` | دالة |
| `وسلو_ميدليوار_أساس_نو_كونتينت_نوع_ريكويست` | `oslo_middleware.base.NoContentTypeRequest` | دالة |
| `وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار` | `oslo_middleware.stats.StatsMiddleware` | دالة |
| `وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_دوت_فروم_فيرسيون` | `oslo_middleware.stats.StatsMiddleware.strip_dot_from_version` | دالة |
| `وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_شورت_ويد` | `oslo_middleware.stats.StatsMiddleware.strip_short_uuid` | دالة |
| `وسلو_ميدليوار_إحصاءات_إحصاءات_ميدليوار_ستريب_ويد` | `oslo_middleware.stats.StatsMiddleware.strip_uuid` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_اوث_ينتري` | `oslo_middleware.basic_auth.AuthEntry` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_اوث_ينتري_2` | `oslo_middleware.basic_auth.auth_entry` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_اوثينتيكات` | `oslo_middleware.basic_auth.authenticate` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_بارس_توكين` | `oslo_middleware.basic_auth.parse_token` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_بارس_هيدير` | `oslo_middleware.basic_auth.parse_header` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_بارس_ينتري` | `oslo_middleware.basic_auth.parse_entry` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_باسيك_اوث_ميدليوار` | `oslo_middleware.basic_auth.BasicAuthMiddleware` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_باسيك_اوث_ميدليوار_فورمات_استثناء` | `oslo_middleware.basic_auth.BasicAuthMiddleware.format_exception` | دالة |
| `وسلو_ميدليوار_باسيك_اوث_فاليدات_اوث_ملف` | `oslo_middleware.basic_auth.validate_auth_file` | دالة |
| `وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار` | `oslo_middleware.tracing.TracingMiddleware` | دالة |
| `وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار_بروسيس_ريسبونس` | `oslo_middleware.tracing.TracingMiddleware.process_response` | دالة |
| `وسلو_ميدليوار_تراسينج_تراسينج_ميدليوار_بروسيس_ريكويست` | `oslo_middleware.tracing.TracingMiddleware.process_request` | دالة |
| `وسلو_ميدليوار_تراسينج_شوتدون_تراسينج` | `oslo_middleware.tracing.shutdown_tracing` | دالة |
| `وسلو_ميدليوار_تراسينج_ضبط_ديفاولتس` | `oslo_middleware.tracing.set_defaults` | دالة |
| `وسلو_ميدليوار_تراسينج_ينيت_تراسينج` | `oslo_middleware.tracing.init_tracing` | دالة |
| `وسلو_ميدليوار_ديبوج_ديبوج` | `oslo_middleware.debug.Debug` | دالة |
| `وسلو_ميدليوار_ديبوج_ديبوج_برينت_جينيراتور` | `oslo_middleware.debug.Debug.print_generator` | دالة |
| `وسلو_ميدليوار_ريكويست_يد_ريكويست_يد` | `oslo_middleware.request_id.RequestId` | دالة |
| `وسلو_ميدليوار_ريكويست_يد_ريكويست_يد_ضبط_جلوبال_ريق_يد` | `oslo_middleware.request_id.RequestId.set_global_req_id` | دالة |
| `وسلو_ميدليوار_سيزيليميت_ريكويست_بودي_حجم_ليميتير` | `oslo_middleware.sizelimit.RequestBodySizeLimiter` | دالة |
| `وسلو_ميدليوار_سيزيليميت_ليميتينج_ريدير` | `oslo_middleware.sizelimit.LimitingReader` | دالة |
| `وسلو_ميدليوار_سيزيليميت_ليميتينج_ريدير_اقرأ` | `oslo_middleware.sizelimit.LimitingReader.read` | دالة |
| `وسلو_ميدليوار_كاتش_يرورس_كاتش_يرورس` | `oslo_middleware.catch_errors.CatchErrors` | دالة |
| `وسلو_ميدليوار_كورس_CORS` | `oslo_middleware.cors.CORS` | دالة |
| `وسلو_ميدليوار_كورس_CORS_أضف_وريجين` | `oslo_middleware.cors.CORS.add_origin` | دالة |
| `وسلو_ميدليوار_كورس_CORS_بروسيس_ريسبونس` | `oslo_middleware.cors.CORS.process_response` | دالة |
| `وسلو_ميدليوار_كورس_CORS_فاكتوري` | `oslo_middleware.cors.CORS.factory` | دالة |
| `وسلو_ميدليوار_كورس_الويد_وريجين` | `oslo_middleware.cors.AllowedOrigin` | دالة |
| `وسلو_ميدليوار_كورس_ضبط_ديفاولتس` | `oslo_middleware.cors.set_defaults` | دالة |
| `وسلو_ميدليوار_كورس_ينفاليد_وريجين_خطأ` | `oslo_middleware.cors.InvalidOriginError` | دالة |
| `وسلو_ميدليوار_كوريلاتيون_يد_كوريلاتيون_يد` | `oslo_middleware.correlation_id.CorrelationId` | دالة |
| `وسلو_ميدليوار_كوريلاتيون_يد_كوريلاتيون_يد_بروسيس_ريكويست` | `oslo_middleware.correlation_id.CorrelationId.process_request` | دالة |
| `وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_HTTP_بروكسي_إلى_WSGI` | `oslo_middleware.http_proxy_to_wsgi.HTTPProxyToWSGI` | دالة |
| `وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_HTTP_بروكسي_إلى_WSGI_بروسيس_ريكويست` | `oslo_middleware.http_proxy_to_wsgi.HTTPProxyToWSGI.process_request` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_أساس_يكستينسيون` | `oslo_middleware.healthcheck.pluginbase.HealthcheckBaseExtension` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_أساس_يكستينسيون_هيلثتشيك` | `oslo_middleware.healthcheck.pluginbase.HealthcheckBaseExtension.healthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_بلوجينباس_هيلثتشيك_نتيجة` | `oslo_middleware.healthcheck.pluginbase.HealthcheckResult` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_فيليس_بورتس_هيلثتشيك` | `oslo_middleware.healthcheck.disable_by_file.DisableByFilesPortsHealthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_فيليس_بورتس_هيلثتشيك_هيلثتشيك` | `oslo_middleware.healthcheck.disable_by_file.DisableByFilesPortsHealthcheck.healthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_ملف_هيلثتشيك` | `oslo_middleware.healthcheck.disable_by_file.DisableByFileHealthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_ديسابل_حسب_ملف_هيلثتشيك_هيلثتشيك` | `oslo_middleware.healthcheck.disable_by_file.DisableByFileHealthcheck.healthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ريسون` | `oslo_middleware.healthcheck.Reason` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك` | `oslo_middleware.healthcheck.Healthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_اب_فاكتوري` | `oslo_middleware.healthcheck.Healthcheck.app_factory` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_بروسيس_ريكويست` | `oslo_middleware.healthcheck.Healthcheck.process_request` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_فاكتوري` | `oslo_middleware.healthcheck.Healthcheck.factory` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_ينابل_حسب_فيليس_هيلثتشيك` | `oslo_middleware.healthcheck.enable_by_files.EnableByFilesHealthcheck` | دالة |
| `وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_ينابل_حسب_فيليس_هيلثتشيك_هيلثتشيك` | `oslo_middleware.healthcheck.enable_by_files.EnableByFilesHealthcheck.healthcheck` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس` | `oslo_middleware.opts.list_opts` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_باسيك_اوث` | `oslo_middleware.opts.list_opts_basic_auth` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_تراسينج` | `oslo_middleware.opts.list_opts_tracing` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_سيزيليميت` | `oslo_middleware.opts.list_opts_sizelimit` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_كورس` | `oslo_middleware.opts.list_opts_cors` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_هتب_بروكسي_إلى_وسجي` | `oslo_middleware.opts.list_opts_http_proxy_to_wsgi` | دالة |
| `وسلو_ميدليوار_وبتس_قائمة_وبتس_هيلثتشيك` | `oslo_middleware.opts.list_opts_healthcheck` | دالة |
| `وسلو_ميدليوار_يكسيبتيونس_إعداد_ينفاليد` | `oslo_middleware.exceptions.ConfigInvalid` | دالة |
| `وسلو_ميدليوار_أساس_TYPE_تشيكينج` | `oslo_middleware.base.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_إحصاءات_TYPE_تشيكينج` | `oslo_middleware.stats.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_باسيك_اوث_TYPE_تشيكينج` | `oslo_middleware.basic_auth.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_تراسينج_TYPE_تشيكينج` | `oslo_middleware.tracing.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_ENV_ريكويست_ID` | `oslo_middleware.request_id.ENV_REQUEST_ID` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_HTTP_RESP_هيدير_ريكويست_ID` | `oslo_middleware.request_id.HTTP_RESP_HEADER_REQUEST_ID` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_ID_فورمات` | `oslo_middleware.request_id.ID_FORMAT` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_TYPE_تشيكينج` | `oslo_middleware.request_id.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_جلوبال_REQ_ID` | `oslo_middleware.request_id.GLOBAL_REQ_ID` | ثابت |
| `وسلو_ميدليوار_ريكويست_يد_ينباوند_هيدير` | `oslo_middleware.request_id.INBOUND_HEADER` | ثابت |
| `وسلو_ميدليوار_سيزيليميت_TYPE_تشيكينج` | `oslo_middleware.sizelimit.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_كورس_TYPE_تشيكينج` | `oslo_middleware.cors.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_كوريلاتيون_يد_TYPE_تشيكينج` | `oslo_middleware.correlation_id.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_هتب_بروكسي_إلى_وسجي_TYPE_تشيكينج` | `oslo_middleware.http_proxy_to_wsgi.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_TYPE_تشيكينج` | `oslo_middleware.healthcheck.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_بلوجينباس_TYPE_تشيكينج` | `oslo_middleware.healthcheck.pluginbase.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_ديسابل_حسب_ملف_TYPE_تشيكينج` | `oslo_middleware.healthcheck.disable_by_file.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_HTML_ريسبونس_تيمبلات` | `oslo_middleware.healthcheck.Healthcheck.HTML_RESPONSE_TEMPLATE` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_PLAIN_ريسبونس_تيمبلات` | `oslo_middleware.healthcheck.Healthcheck.PLAIN_RESPONSE_TEMPLATE` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_هيلثتشيك_ناميسباك` | `oslo_middleware.healthcheck.Healthcheck.NAMESPACE` | ثابت |
| `وسلو_ميدليوار_هيلثتشيك_ينابل_حسب_فيليس_TYPE_تشيكينج` | `oslo_middleware.healthcheck.enable_by_files.TYPE_CHECKING` | ثابت |
| `وسلو_ميدليوار_وبتس_TYPE_تشيكينج` | `oslo_middleware.opts.TYPE_CHECKING` | ثابت |
