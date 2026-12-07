"""مولّد تلقائياً — مكتبة monosmith لـ APL.

مكتبة monosmith_launcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية monosmith_launcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MONOSMITH_FUNCS = {
    "مونوسميث_لاونتشير_ريليس_دونلود_ارتشيف_اسم_مابير_ارتشيف_اسم": "monosmith_launcher.release_download.archive_name_mapper.archive_name",
    "مونوسميث_لاونتشير_ريليس_دونلود_ارتشيف_اسم_مابير_سيستيم_من": "monosmith_launcher.release_download.archive_name_mapper.system_of",
    "مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_دونلود_أساس": "monosmith_launcher.release_download.releases_client.download_base",
    "مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_ريليس_ملف": "monosmith_launcher.release_download.releases_client.release_file",
    "مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_نيويست_ريليس": "monosmith_launcher.release_download.releases_client.newest_release",
    "مونوسميث_لاونتشير_ريليس_دونلود_ينستال_فيرسيون_وس_كاس_ينستال_فيرسيون": "monosmith_launcher.release_download.install_version_use_case.install_version",
    "مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_ريسولف_بروجرام": "monosmith_launcher.smith_run.run_smith_use_case.resolve_program",
    "مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_شغّل_سميث": "monosmith_launcher.smith_run.run_smith_use_case.run_smith",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_تشيك_ارتشيف": "monosmith_launcher.signature_check.verify_checksums_algorithm.check_archive",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_فيريفي_مينيسيجن": "monosmith_launcher.signature_check.verify_checksums_algorithm.verify_minisign",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_ليستيد_ديجيست": "monosmith_launcher.signature_check.verify_checksums_algorithm.listed_digest",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_يد_25519_الجوريثم_فيريفي": "monosmith_launcher.signature_check.ed25519_algorithm.verify",
    "مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_بين_ين": "monosmith_launcher.version_choice.choose_version_policy.pin_in",
    "مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_تشوس_فيرسيون": "monosmith_launcher.version_choice.choose_version_policy.choose_version",
    "مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_كومبار_فيرسيونس": "monosmith_launcher.version_choice.choose_version_policy.compare_versions",
    "مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_وركسباك_بين": "monosmith_launcher.version_choice.choose_version_policy.workspace_pin",
    "مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_بروجرام_اسم": "monosmith_launcher.version_store.version_store_repository.program_name",
    "مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_بروجرام_مسار": "monosmith_launcher.version_store.version_store_repository.program_path",
    "مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_فيرسيونس_دير": "monosmith_launcher.version_store.version_store_repository.versions_dir",
    "مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_نيويست_ينستاليد": "monosmith_launcher.version_store.version_store_repository.newest_installed",
}

MONOSMITH_CONSTS = {
    "مونوسميث_لاونتشير_ريليس_دونلود_ينستال_فيرسيون_وس_كاس_ريليس_بوبليك_KEY": "monosmith_launcher.release_download.install_version_use_case.RELEASE_PUBLIC_KEY",
    "مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_ريليس_بوبليك_KEY": "monosmith_launcher.smith_run.run_smith_use_case.RELEASE_PUBLIC_KEY",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_ريليس_بوبليك_KEY": "monosmith_launcher.signature_check.RELEASE_PUBLIC_KEY",
    "مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_ريليس_بوبليك_KEY": "monosmith_launcher.signature_check.verify_checksums_algorithm.RELEASE_PUBLIC_KEY",
}

IMPORT_MODULES = ['monosmith_launcher', 'monosmith_launcher.release_download.archive_name_mapper', 'monosmith_launcher.release_download.install_version_use_case', 'monosmith_launcher.release_download.releases_client', 'monosmith_launcher.signature_check', 'monosmith_launcher.signature_check.ed25519_algorithm', 'monosmith_launcher.signature_check.verify_checksums_algorithm', 'monosmith_launcher.smith_run.run_smith_use_case', 'monosmith_launcher.version_choice.choose_version_policy', 'monosmith_launcher.version_store.version_store_repository']
IMPORT_CHECK = r"(?<![\w.])(?:monosmith_launcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MONOSMITH_HELP = [
    "# monosmith - مكتبة monosmith_launcher للغة APL",
]

_MONOSMITH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _monosmith_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MONOSMITH_CONSTS:
        return MONOSMITH_CONSTS[word]
    if word in MONOSMITH_FUNCS:
        return MONOSMITH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MONOSMITH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MONOSMITH_TOKEN.sub(_monosmith_replace, text)
