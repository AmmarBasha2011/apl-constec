"""مولّد تلقائياً — مكتبة constec لـ APL.

مكتبة constec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية constec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONSTEC_FUNCS = {
    "كونستيك_دب_ابس_كونستيك_دب_إعداد": "constec.db.apps.ConstecDbConfig",
    "كونستيك_دب_ميجراتيونس_0001_ينيتيال_ميجراتيون": "constec.db.migrations.0001_initial.Migration",
    "كونستيك_دب_ميجراتيونس_0002_مودول_ليفيل_ميجراتيون": "constec.db.migrations.0002_module_level.Migration",
    "كونستيك_دب_ميجراتيونس_0003_احذف_مودول_ليفيل_ميجراتيون": "constec.db.migrations.0003_remove_module_level.Migration",
    "كونستيك_دب_ميجراتيونس_0004_رينام_ينتيتيس_كومباني_كويت_يدكس_ينتيتيس_كومباني_ي_2_ك_50_ف_يدكس_اند_مور_ميجراتيون": "constec.db.migrations.0004_rename_entities_company_cuit_idx_entities_company_e2c50f_idx_and_more.Migration",
    "كونستيك_دب_ميجراتيونس_0008_دجانجو_6_كومباتيبيليتي_ميجراتيون": "constec.db.migrations.0008_django6_compatibility.Migration",
    "كونستيك_دب_ميجراتيونس_0009_فيكس_اكتيون_نولابل_فيلدس_ميجراتيون": "constec.db.migrations.0009_fix_action_nullable_fields.Migration",
    "كونستيك_دب_ميجراتيونس_0010_رينام_ويبهوك_إلى_هتب_ريكويست_رينام_هتب_ريكويست_إلى_ويبهوك": "constec.db.migrations.0010_rename_webhook_to_http_request.rename_http_request_to_webhook",
    "كونستيك_دب_ميجراتيونس_0010_رينام_ويبهوك_إلى_هتب_ريكويست_رينام_ويبهوك_إلى_هتب_ريكويست": "constec.db.migrations.0010_rename_webhook_to_http_request.rename_webhook_to_http_request",
    "كونستيك_دب_ميجراتيونس_0010_رينام_ويبهوك_إلى_هتب_ريكويست_ميجراتيون": "constec.db.migrations.0010_rename_webhook_to_http_request.Migration",
    "كونستيك_دب_ميجراتيونس_0013_أضف_ورج_ليفيل_اوتوماتيون_فيلدس_اعكس_ميجرات_كريتيد_حسب": "constec.db.migrations.0013_add_org_level_automation_fields.reverse_migrate_created_by",
    "كونستيك_دب_ميجراتيونس_0013_أضف_ورج_ليفيل_اوتوماتيون_فيلدس_ميجرات_كريتيد_حسب_إلى_وسير": "constec.db.migrations.0013_add_org_level_automation_fields.migrate_created_by_to_user",
    "كونستيك_دب_ميجراتيونس_0013_أضف_ورج_ليفيل_اوتوماتيون_فيلدس_ميجراتيون": "constec.db.migrations.0013_add_org_level_automation_fields.Migration",
    "كونستيك_دب_ميجراتيونس_0014_التير_كومبانيوسيراكسيس_خيارات_اند_مور_ميجراتيون": "constec.db.migrations.0014_alter_companyuseraccess_options_and_more.Migration",
    "كونستيك_سيرفيسيس_ينكريبتيون_ديكريبت_باسورد": "constec.services.encryption.decrypt_password",
    "كونستيك_سيرفيسيس_ينكريبتيون_ينكريبت_باسورد": "constec.services.encryption.encrypt_password",
    "كونستيك_سيرفيسيس_ينكريبتيون_ينكريبتيون_سيرفيك": "constec.services.encryption.EncryptionService",
    "كونستيك_سيرفيسيس_ينكريبتيون_ينكريبتيون_سيرفيك_ديكريبت": "constec.services.encryption.EncryptionService.decrypt",
    "كونستيك_سيرفيسيس_ينكريبتيون_ينكريبتيون_سيرفيك_ينكريبت": "constec.services.encryption.EncryptionService.encrypt",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_API_خطأ": "constec.shared.exceptions.ConstecAPIError",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_اوثينتيكاتيون_خطأ": "constec.shared.exceptions.ConstecAuthenticationError",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_خطأ": "constec.shared.exceptions.ConstecError",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_فاليداتيون_خطأ": "constec.shared.exceptions.ConstecValidationError",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_كونيكتيون_خطأ": "constec.shared.exceptions.ConstecConnectionError",
    "كونستيك_شاريد_يكسيبتيونس_كونستيك_نوت_فاوند_خطأ": "constec.shared.exceptions.ConstecNotFoundError",
    "كونستيك_وتيلس_باسورد_فيريفي_باسورد": "constec.utils.password.verify_password",
    "كونستيك_وتيلس_باسورد_هاش_باسورد": "constec.utils.password.hash_password",
    "كونستيك_وتيلس_كويت_فاليدات_كويت": "constec.utils.cuit.validate_cuit",
    "كونستيك_وتيلس_كويت_فورمات_كويت": "constec.utils.cuit.format_cuit",
    "كونستيك_وتيلس_كويت_نورماليز_كويت": "constec.utils.cuit.normalize_cuit",
}

CONSTEC_CONSTS = {
}

IMPORT_MODULES = ['constec', 'constec.db.apps', 'constec.db.migrations.0001_initial', 'constec.db.migrations.0002_module_level', 'constec.db.migrations.0003_remove_module_level', 'constec.db.migrations.0004_rename_entities_company_cuit_idx_entities_company_e2c50f_idx_and_more', 'constec.db.migrations.0008_django6_compatibility', 'constec.db.migrations.0009_fix_action_nullable_fields', 'constec.db.migrations.0010_rename_webhook_to_http_request', 'constec.db.migrations.0013_add_org_level_automation_fields', 'constec.db.migrations.0014_alter_companyuseraccess_options_and_more', 'constec.services.encryption', 'constec.shared.exceptions', 'constec.utils.cuit', 'constec.utils.password']
IMPORT_CHECK = r"(?<![\w.])(?:constec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONSTEC_HELP = [
    "# constec - مكتبة constec للغة APL",
]

_CONSTEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _constec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONSTEC_CONSTS:
        return CONSTEC_CONSTS[word]
    if word in CONSTEC_FUNCS:
        return CONSTEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONSTEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONSTEC_TOKEN.sub(_constec_replace, text)
