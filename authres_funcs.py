"""مولّد تلقائياً — مكتبة authres لـ APL.

مكتبة authres للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية authres، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTHRES_FUNCS = {
    "اوثريس_ارك_ARC_اوثينتيكاتيون_نتيجة": "authres.arc.ARCAuthenticationResult",
    "اوثريس_اوثينتيكاتيون_ريسولتس_هيدير": "authres.AuthenticationResultsHeader",
    "اوثريس_اوثينتيكاتيون_ريسولتس_هيدير_بارس": "authres.AuthenticationResultsHeader.parse",
    "اوثريس_اوثينتيكاتيون_ريسولتس_هيدير_بارس_قيمة": "authres.AuthenticationResultsHeader.parse_value",
    "اوثريس_بارس": "authres.parse",
    "اوثريس_بارس_قيمة": "authres.parse_value",
    "اوثريس_دكيم_ادسب_دكيمادسب_اوثينتيكاتيون_نتيجة": "authres.dkim_adsp.DKIMADSPAuthenticationResult",
    "اوثريس_دكيم_ب_DKIM_اوثينتيكاتيون_نتيجة": "authres.dkim_b.DKIMAuthenticationResult",
    "اوثريس_دكيم_ب_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور": "authres.dkim_b.DKIMAuthenticationResult.match_signature",
    "اوثريس_دمارك_DMARC_اوثينتيكاتيون_نتيجة": "authres.dmarc.DMARCAuthenticationResult",
    "اوثريس_رفس_RRVS_اوثينتيكاتيون_نتيجة": "authres.rrvs.RRVSAuthenticationResult",
    "اوثريس_سميم_SMIME_اوثينتيكاتيون_نتيجة": "authres.smime.SMIMEAuthenticationResult",
    "اوثريس_فبر_VBR_اوثينتيكاتيون_نتيجة": "authres.vbr.VBRAuthenticationResult",
    "اوثريس_فيتور_كونتيكست": "authres.FeatureContext",
    "اوثريس_فيتور_كونتيكست_بارس": "authres.FeatureContext.parse",
    "اوثريس_فيتور_كونتيكست_بارس_قيمة": "authres.FeatureContext.parse_value",
    "اوثريس_فيتور_كونتيكست_نتيجة": "authres.FeatureContext.result",
    "اوثريس_فيتور_كونتيكست_هيدير": "authres.FeatureContext.header",
    "اوثريس_كل_فيتوريس": "authres.all_features",
    "اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة": "authres.core.DKIMAuthenticationResult",
    "اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور": "authres.core.DKIMAuthenticationResult.match_signature",
    "اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_طابق_سيجناتور_الجوريثم": "authres.core.DKIMAuthenticationResult.match_signature_algorithm",
    "اوثريس_كور_IP_ريف_اوثينتيكاتيون_نتيجة": "authres.core.IPRevAuthenticationResult",
    "اوثريس_كور_SPF_اوثينتيكاتيون_نتيجة": "authres.core.SPFAuthenticationResult",
    "اوثريس_كور_أساس_اوثينتيكاتيون_نتيجة": "authres.core.BaseAuthenticationResult",
    "اوثريس_كور_اوث_ريس_خطأ": "authres.core.AuthResError",
    "اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير": "authres.core.AuthenticationResultsHeader",
    "اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_بارس": "authres.core.AuthenticationResultsHeader.parse",
    "اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_بارس_قيمة": "authres.core.AuthenticationResultsHeader.parse_value",
    "اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_هيدير_قيمة": "authres.core.AuthenticationResultsHeader.header_value",
    "اوثريس_كور_اوثينتيكاتيون_نتيجة": "authres.core.AuthenticationResult",
    "اوثريس_كور_اوثينتيكاتيون_نتيجة_بروبيرتي": "authres.core.AuthenticationResultProperty",
    "اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة": "authres.core.DomainKeysAuthenticationResult",
    "اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة_طابق_سيجناتور": "authres.core.DomainKeysAuthenticationResult.match_signature",
    "اوثريس_كور_سمتباوث_اوثينتيكاتيون_نتيجة": "authres.core.SMTPAUTHAuthenticationResult",
    "اوثريس_كور_سينتاكس_خطأ": "authres.core.SyntaxError",
    "اوثريس_كور_سيندير_ID_اوثينتيكاتيون_نتيجة": "authres.core.SenderIDAuthenticationResult",
    "اوثريس_كور_فيتوريس": "authres.core_features",
    "اوثريس_كور_كوتابل_قيمة": "authres.core.QuotableValue",
    "اوثريس_كور_كوتابل_قيمة_كوت_يف_نيديد": "authres.core.QuotableValue.quote_if_needed",
    "اوثريس_كور_لاشيء_اوثينتيكاتيون_نتيجة": "authres.core.NoneAuthenticationResult",
    "اوثريس_كور_ماك_نتيجة_كلاس_بروبيرتيس": "authres.core.make_result_class_properties",
    "اوثريس_كور_ورفان_كومينت_خطأ": "authres.core.OrphanCommentError",
    "اوثريس_كور_ونسوبورتيد_فيرسيون_خطأ": "authres.core.UnsupportedVersionError",
    "اوثريس_كور_يسر": "authres.core.isre",
    "اوثريس_نتيجة": "authres.result",
    "اوثريس_هيدير": "authres.header",
}

AUTHRES_CONSTS = {
    "اوثريس_KTEXT_باتيرن": "authres.KTEXT_PATTERN",
    "اوثريس_PTEXT_باتيرن": "authres.PTEXT_PATTERN",
    "اوثريس_ارك_ARC_اوثينتيكاتيون_نتيجة_ميثود": "authres.arc.ARCAuthenticationResult.METHOD",
    "اوثريس_دكيم_ادسب_دكيمادسب_اوثينتيكاتيون_نتيجة_ميثود": "authres.dkim_adsp.DKIMADSPAuthenticationResult.METHOD",
    "اوثريس_دمارك_DMARC_اوثينتيكاتيون_نتيجة_ميثود": "authres.dmarc.DMARCAuthenticationResult.METHOD",
    "اوثريس_رفس_RRVS_اوثينتيكاتيون_نتيجة_ميثود": "authres.rrvs.RRVSAuthenticationResult.METHOD",
    "اوثريس_رفك2045_TOKEN_باتيرن": "authres.RFC2045_TOKEN_PATTERN",
    "اوثريس_رفك5234_VCHAR_باتيرن": "authres.RFC5234_VCHAR_PATTERN",
    "اوثريس_رفك5234_WSP_باتيرن": "authres.RFC5234_WSP_PATTERN",
    "اوثريس_رفك532_ATEXT_باتيرن": "authres.RFC5322_ATEXT_PATTERN",
    "اوثريس_رفك532_CTEXT_باتيرن": "authres.RFC5322_CTEXT_PATTERN",
    "اوثريس_رفك532_FWS_باتيرن": "authres.RFC5322_FWS_PATTERN",
    "اوثريس_رفك532_QTEXT_باتيرن": "authres.RFC5322_QTEXT_PATTERN",
    "اوثريس_رفك532_كوتيد_PAIR_باتيرن": "authres.RFC5322_QUOTED_PAIR_PATTERN",
    "اوثريس_سميم_SMIME_اوثينتيكاتيون_نتيجة_ميثود": "authres.smime.SMIMEAuthenticationResult.METHOD",
    "اوثريس_فبر_VBR_اوثينتيكاتيون_نتيجة_ميثود": "authres.vbr.VBRAuthenticationResult.METHOD",
    "اوثريس_كور_DKIM_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.DKIMAuthenticationResult.METHOD",
    "اوثريس_كور_IP_ريف_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.IPRevAuthenticationResult.METHOD",
    "اوثريس_كور_KTEXT_باتيرن": "authres.core.KTEXT_PATTERN",
    "اوثريس_كور_PTEXT_باتيرن": "authres.core.PTEXT_PATTERN",
    "اوثريس_كور_SPF_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.SPFAuthenticationResult.METHOD",
    "اوثريس_كور_اوثينتيكاتيون_ريسولتس_هيدير_هيدير_FIELD_NAME": "authres.core.AuthenticationResultsHeader.HEADER_FIELD_NAME",
    "اوثريس_كور_دومين_مفاتيح_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.DomainKeysAuthenticationResult.METHOD",
    "اوثريس_كور_رفك2045_TOKEN_باتيرن": "authres.core.RFC2045_TOKEN_PATTERN",
    "اوثريس_كور_رفك5234_VCHAR_باتيرن": "authres.core.RFC5234_VCHAR_PATTERN",
    "اوثريس_كور_رفك5234_WSP_باتيرن": "authres.core.RFC5234_WSP_PATTERN",
    "اوثريس_كور_رفك532_ATEXT_باتيرن": "authres.core.RFC5322_ATEXT_PATTERN",
    "اوثريس_كور_رفك532_CTEXT_باتيرن": "authres.core.RFC5322_CTEXT_PATTERN",
    "اوثريس_كور_رفك532_FWS_باتيرن": "authres.core.RFC5322_FWS_PATTERN",
    "اوثريس_كور_رفك532_QTEXT_باتيرن": "authres.core.RFC5322_QTEXT_PATTERN",
    "اوثريس_كور_رفك532_كوتيد_PAIR_باتيرن": "authres.core.RFC5322_QUOTED_PAIR_PATTERN",
    "اوثريس_كور_سمتباوث_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.SMTPAUTHAuthenticationResult.METHOD",
    "اوثريس_كور_سيندير_ID_اوثينتيكاتيون_نتيجة_ميثود": "authres.core.SenderIDAuthenticationResult.METHOD",
    "اوثريس_مودول": "authres.MODULE",
}

IMPORT_MODULES = ['authres', 'authres.arc', 'authres.core', 'authres.dkim_adsp', 'authres.dkim_b', 'authres.dmarc', 'authres.rrvs', 'authres.smime', 'authres.vbr']
IMPORT_CHECK = r"(?<![\w.])(?:authres)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTHRES_HELP = [
    "# authres - مكتبة authres للغة APL",
]

_AUTHRES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _authres_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTHRES_CONSTS:
        return AUTHRES_CONSTS[word]
    if word in AUTHRES_FUNCS:
        return AUTHRES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTHRES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTHRES_TOKEN.sub(_authres_replace, text)
