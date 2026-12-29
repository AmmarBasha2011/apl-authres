Last updated: 2026-12-04

# مكتبة authres للغة APL

مكتبة authres للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `authres`.

## التثبيت

```
عمار مكتبة تحميل authres
```

أو من داخل مشروعك:

```apl
استورد authres
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `authres`، فلازم تكون متسطبة:

```
pip install authres
```

## الكلمات اللي بتضيفها

**81 عنصراً عربياً** (الدوال: 47، الثوابت: 34).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوثريس_ارك_ARC_اوثينتيكاتيون_نتيجة` | `authres.arc.ARCAuthenticationResult` | دالة |
| `اوثريس_اوثينتيكاتيون_ريسولتس_هيدير` | `authres.AuthenticationResultsHeader` | دالة |
| `اوثريس_اوثينتيكاتيون_ريسولتس_هيدير_بارس` | `authres.AuthenticationResultsHeader.parse` | دالة |
| `اوثريس_اوثينتيكاتيون_ريسولتس_هيدير_بارس_قيمة` | `authres.AuthenticationResultsHeader.parse_value` | دالة |
| `اوثريس_بارس` | `authres.parse` | دالة |
| `اوثريس_بارس_قيمة` | `authres.parse_value` | دالة |
| `اوثريس_دكيم_ادسب_دكيمادسب_اوثينتيكاتيون_نتيجة` | `authres.dkim_adsp.DKIMADSPAuthenticationResult` | دالة |
| `اوثريس_دكيم_ب_DKIM_اوثينتيكاتيون_نتيجة` | `authres.dkim_b.DKIMAuthenticationResult` | دالة |
| `اوثريس_دكيم_ب_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور` | `authres.dkim_b.DKIMAuthenticationResult.match_signature` | دالة |
| `اوثريس_دمارك_DMARC_اوثينتيكاتيون_نتيجة` | `authres.dmarc.DMARCAuthenticationResult` | دالة |
| `اوثريس_رفس_RRVS_اوثينتيكاتيون_نتيجة` | `authres.rrvs.RRVSAuthenticationResult` | دالة |
| `اوثريس_سميم_SMIME_اوثينتيكاتيون_نتيجة` | `authres.smime.SMIMEAuthenticationResult` | دالة |
| `اوثريس_فبر_VBR_اوثينتيكاتيون_نتيجة` | `authres.vbr.VBRAuthenticationResult` | دالة |
| `اوثريس_فيتور_كونتيكست` | `authres.FeatureContext` | دالة |
| `اوثريس_فيتور_كونتيكست_بارس` | `authres.FeatureContext.parse` | دالة |
| `اوثريس_فيتور_كونتيكست_بارس_قيمة` | `authres.FeatureContext.parse_value` | دالة |
| `اوثريس_فيتور_كونتيكست_نتيجة` | `authres.FeatureContext.result` | دالة |
| `اوثريس_فيتور_كونتيكست_هيدير` | `authres.FeatureContext.header` | دالة |
| `اوثريس_كل_فيتوريس` | `authres.all_features` | دالة |
| `اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة` | `authres.core.DKIMAuthenticationResult` | دالة |
| `اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور` | `authres.core.DKIMAuthenticationResult.match_signature` | دالة |
| `اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور_الجوريثم` | `authres.core.DKIMAuthenticationResult.match_signature_algorithm` | دالة |
| `اوثريس_كور_IP_ريف_اوثينتيكاتيون_نتيجة` | `authres.core.IPRevAuthenticationResult` | دالة |
| `اوثريس_كور_SPF_اوثينتيكاتيون_نتيجة` | `authres.core.SPFAuthenticationResult` | دالة |
| `اوثريس_كور_أساس_اوثينتيكاتيون_نتيجة` | `authres.core.BaseAuthenticationResult` | دالة |
| `اوثريس_كور_اوث_ريس_خطأ` | `authres.core.AuthResError` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير` | `authres.core.AuthenticationResultsHeader` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_بارس` | `authres.core.AuthenticationResultsHeader.parse` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_بارس_قيمة` | `authres.core.AuthenticationResultsHeader.parse_value` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_هيدير_قيمة` | `authres.core.AuthenticationResultsHeader.header_value` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_نتيجة` | `authres.core.AuthenticationResult` | دالة |
| `اوثريس_كور_اوثينتيكاتيون_نتيجة_بروبيرتي` | `authres.core.AuthenticationResultProperty` | دالة |
| `اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة` | `authres.core.DomainKeysAuthenticationResult` | دالة |
| `اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة_طابق_سيجناتور` | `authres.core.DomainKeysAuthenticationResult.match_signature` | دالة |
| `اوثريس_كور_سمتباوث_اوثينتيكاتيون_نتيجة` | `authres.core.SMTPAUTHAuthenticationResult` | دالة |
| `اوثريس_كور_سينتاكس_خطأ` | `authres.core.SyntaxError` | دالة |
| `اوثريس_كور_سيندير_ID_اوثينتيكاتيون_نتيجة` | `authres.core.SenderIDAuthenticationResult` | دالة |
| `اوثريس_كور_فيتوريس` | `authres.core_features` | دالة |
| `اوثريس_كور_كوتابل_قيمة` | `authres.core.QuotableValue` | دالة |
| `اوثريس_كور_كوتابل_قيمة_كوت_يف_نيديد` | `authres.core.QuotableValue.quote_if_needed` | دالة |
| `اوثريس_كور_لاشيء_اوثينتيكاتيون_نتيجة` | `authres.core.NoneAuthenticationResult` | دالة |
| `اوثريس_كور_ماك_نتيجة_كلاس_بروبيرتيس` | `authres.core.make_result_class_properties` | دالة |
| `اوثريس_كور_ورفان_كومينت_خطأ` | `authres.core.OrphanCommentError` | دالة |
| `اوثريس_كور_ونسوبورتيد_فيرسيون_خطأ` | `authres.core.UnsupportedVersionError` | دالة |
| `اوثريس_كور_يسر` | `authres.core.isre` | دالة |
| `اوثريس_نتيجة` | `authres.result` | دالة |
| `اوثريس_هيدير` | `authres.header` | دالة |
| `اوثريس_KTEXT_باتيرن` | `authres.KTEXT_PATTERN` | ثابت |
| `اوثريس_PTEXT_باتيرن` | `authres.PTEXT_PATTERN` | ثابت |
| `اوثريس_ارك_ARC_اوثينتيكاتيون_نتيجة_ميثود` | `authres.arc.ARCAuthenticationResult.METHOD` | ثابت |
| `اوثريس_دكيم_ادسب_دكيمادسب_اوثينتيكاتيون_نتيجة_ميثود` | `authres.dkim_adsp.DKIMADSPAuthenticationResult.METHOD` | ثابت |
| `اوثريس_دمارك_DMARC_اوثينتيكاتيون_نتيجة_ميثود` | `authres.dmarc.DMARCAuthenticationResult.METHOD` | ثابت |
| `اوثريس_رفس_RRVS_اوثينتيكاتيون_نتيجة_ميثود` | `authres.rrvs.RRVSAuthenticationResult.METHOD` | ثابت |
| `اوثريس_رفك2045_TOKEN_باتيرن` | `authres.RFC2045_TOKEN_PATTERN` | ثابت |
| `اوثريس_رفك5234_VCHAR_باتيرن` | `authres.RFC5234_VCHAR_PATTERN` | ثابت |
| `اوثريس_رفك5234_WSP_باتيرن` | `authres.RFC5234_WSP_PATTERN` | ثابت |
| `اوثريس_رفك532_ATEXT_باتيرن` | `authres.RFC5322_ATEXT_PATTERN` | ثابت |
| `اوثريس_رفك532_CTEXT_باتيرن` | `authres.RFC5322_CTEXT_PATTERN` | ثابت |
| `اوثريس_رفك532_FWS_باتيرن` | `authres.RFC5322_FWS_PATTERN` | ثابت |
| `اوثريس_رفك532_QTEXT_باتيرن` | `authres.RFC5322_QTEXT_PATTERN` | ثابت |
| `اوثريس_رفك532_كوتيد_PAIR_باتيرن` | `authres.RFC5322_QUOTED_PAIR_PATTERN` | ثابت |
| `اوثريس_سميم_SMIME_اوثينتيكاتيون_نتيجة_ميثود` | `authres.smime.SMIMEAuthenticationResult.METHOD` | ثابت |
| `اوثريس_فبر_VBR_اوثينتيكاتيون_نتيجة_ميثود` | `authres.vbr.VBRAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.DKIMAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_IP_ريف_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.IPRevAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_KTEXT_باتيرن` | `authres.core.KTEXT_PATTERN` | ثابت |
| `اوثريس_كور_PTEXT_باتيرن` | `authres.core.PTEXT_PATTERN` | ثابت |
| `اوثريس_كور_SPF_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.SPFAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_هيدير_FIELD_NAME` | `authres.core.AuthenticationResultsHeader.HEADER_FIELD_NAME` | ثابت |
| `اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.DomainKeysAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_رفك2045_TOKEN_باتيرن` | `authres.core.RFC2045_TOKEN_PATTERN` | ثابت |
| `اوثريس_كور_رفك5234_VCHAR_باتيرن` | `authres.core.RFC5234_VCHAR_PATTERN` | ثابت |
| `اوثريس_كور_رفك5234_WSP_باتيرن` | `authres.core.RFC5234_WSP_PATTERN` | ثابت |
| `اوثريس_كور_رفك532_ATEXT_باتيرن` | `authres.core.RFC5322_ATEXT_PATTERN` | ثابت |
| `اوثريس_كور_رفك532_CTEXT_باتيرن` | `authres.core.RFC5322_CTEXT_PATTERN` | ثابت |
| `اوثريس_كور_رفك532_FWS_باتيرن` | `authres.core.RFC5322_FWS_PATTERN` | ثابت |
| `اوثريس_كور_رفك532_QTEXT_باتيرن` | `authres.core.RFC5322_QTEXT_PATTERN` | ثابت |
| `اوثريس_كور_رفك532_كوتيد_PAIR_باتيرن` | `authres.core.RFC5322_QUOTED_PAIR_PATTERN` | ثابت |
| `اوثريس_كور_سمتباوث_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.SMTPAUTHAuthenticationResult.METHOD` | ثابت |
| `اوثريس_كور_سيندير_ID_اوثينتيكاتيون_نتيجة_ميثود` | `authres.core.SenderIDAuthenticationResult.METHOD` | ثابت |
| `اوثريس_مودول` | `authres.MODULE` | ثابت |
