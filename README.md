Last updated: 2026-12-07

# مكتبة monosmith للغة APL

مكتبة monosmith_launcher للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `monosmith_launcher`.

## التثبيت

```
عمار مكتبة تحميل monosmith
```

أو من داخل مشروعك:

```apl
استورد monosmith_launcher
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `monosmith_launcher`، فلازم تكون متسطبة:

```
pip install monosmith
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 20، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مونوسميث_لاونتشير_ريليس_دونلود_ارتشيف_اسم_مابير_ارتشيف_اسم` | `monosmith_launcher.release_download.archive_name_mapper.archive_name` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ارتشيف_اسم_مابير_سيستيم_من` | `monosmith_launcher.release_download.archive_name_mapper.system_of` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_دونلود_أساس` | `monosmith_launcher.release_download.releases_client.download_base` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_ريليس_ملف` | `monosmith_launcher.release_download.releases_client.release_file` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ريليسيس_كلينت_نيويست_ريليس` | `monosmith_launcher.release_download.releases_client.newest_release` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ينستال_فيرسيون_وس_كاس_ينستال_فيرسيون` | `monosmith_launcher.release_download.install_version_use_case.install_version` | دالة |
| `مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_ريسولف_بروجرام` | `monosmith_launcher.smith_run.run_smith_use_case.resolve_program` | دالة |
| `مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_شغّل_سميث` | `monosmith_launcher.smith_run.run_smith_use_case.run_smith` | دالة |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_تشيك_ارتشيف` | `monosmith_launcher.signature_check.verify_checksums_algorithm.check_archive` | دالة |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_فيريفي_مينيسيجن` | `monosmith_launcher.signature_check.verify_checksums_algorithm.verify_minisign` | دالة |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_ليستيد_ديجيست` | `monosmith_launcher.signature_check.verify_checksums_algorithm.listed_digest` | دالة |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_يد_25519_الجوريثم_فيريفي` | `monosmith_launcher.signature_check.ed25519_algorithm.verify` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_بين_ين` | `monosmith_launcher.version_choice.choose_version_policy.pin_in` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_تشوس_فيرسيون` | `monosmith_launcher.version_choice.choose_version_policy.choose_version` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_كومبار_فيرسيونس` | `monosmith_launcher.version_choice.choose_version_policy.compare_versions` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_تشويك_تشوس_فيرسيون_بوليسي_وركسباك_بين` | `monosmith_launcher.version_choice.choose_version_policy.workspace_pin` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_بروجرام_اسم` | `monosmith_launcher.version_store.version_store_repository.program_name` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_بروجرام_مسار` | `monosmith_launcher.version_store.version_store_repository.program_path` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_فيرسيونس_دير` | `monosmith_launcher.version_store.version_store_repository.versions_dir` | دالة |
| `مونوسميث_لاونتشير_فيرسيون_ستور_فيرسيون_ستور_ريبوسيتوري_نيويست_ينستاليد` | `monosmith_launcher.version_store.version_store_repository.newest_installed` | دالة |
| `مونوسميث_لاونتشير_ريليس_دونلود_ينستال_فيرسيون_وس_كاس_ريليس_بوبليك_KEY` | `monosmith_launcher.release_download.install_version_use_case.RELEASE_PUBLIC_KEY` | ثابت |
| `مونوسميث_لاونتشير_سميث_شغّل_شغّل_سميث_وس_كاس_ريليس_بوبليك_KEY` | `monosmith_launcher.smith_run.run_smith_use_case.RELEASE_PUBLIC_KEY` | ثابت |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_ريليس_بوبليك_KEY` | `monosmith_launcher.signature_check.RELEASE_PUBLIC_KEY` | ثابت |
| `مونوسميث_لاونتشير_سيجناتور_تشيك_فيريفي_تشيكسومس_الجوريثم_ريليس_بوبليك_KEY` | `monosmith_launcher.signature_check.verify_checksums_algorithm.RELEASE_PUBLIC_KEY` | ثابت |
