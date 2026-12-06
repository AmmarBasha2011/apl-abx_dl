# مكتبة abx_dl للغة APL

مكتبة abx_dl للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `abx_dl`.

## التثبيت

```
عمار مكتبة تحميل abx_dl
```

أو من داخل مشروعك:

```apl
استورد abx_dl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `abx_dl`، فلازم تكون متسطبة:

```
pip install abx-dl
```

## الكلمات اللي بتضيفها

**201 عنصراً عربياً** (الدوال: 182، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابكس_دل_إعداد_بوتستراب_إعداد` | `abx_dl.config.BootstrapConfig` | دالة |
| `ابكس_دل_إعداد_جلب_إعداد` | `abx_dl.config.get_config` | دالة |
| `ابكس_دل_إعداد_جلب_ارتش` | `abx_dl.config.get_arch` | دالة |
| `ابكس_دل_إعداد_جلب_بلوجين_ينف` | `abx_dl.config.get_plugin_env` | دالة |
| `ابكس_دل_إعداد_جلب_ديريفيد_إعداد` | `abx_dl.config.get_derived_config` | دالة |
| `ابكس_دل_إعداد_جلب_ريكويريد_بيناري_ريكويستس` | `abx_dl.config.get_required_binary_requests` | دالة |
| `ابكس_دل_إعداد_جلب_ينيتيال_ينف` | `abx_dl.config.get_initial_env` | دالة |
| `ابكس_دل_إعداد_جلوبال_إعداد` | `abx_dl.config.GlobalConfig` | دالة |
| `ابكس_دل_إعداد_جلوبال_إعداد_ديريف_رونتيم_باثس` | `abx_dl.config.GlobalConfig.derive_runtime_paths` | دالة |
| `ابكس_دل_إعداد_جلوبال_إعداد_فاليدات_تشروم_ساندبوكس` | `abx_dl.config.GlobalConfig.validate_chrome_sandbox` | دالة |
| `ابكس_دل_إعداد_جلوبال_إعداد_يمبتي_وبتيونال_مسار_إلى_لاشيء` | `abx_dl.config.GlobalConfig.empty_optional_path_to_none` | دالة |
| `ابكس_دل_إعداد_حمّل_بلوجين_ستشيما` | `abx_dl.config.load_plugin_schema` | دالة |
| `ابكس_دل_إعداد_رونتيم_إعداد` | `abx_dl.config.RuntimeConfig` | دالة |
| `ابكس_دل_إعداد_ضبط_ديريفيد_إعداد` | `abx_dl.config.set_derived_config` | دالة |
| `ابكس_دل_إعداد_ضبط_وسير_إعداد` | `abx_dl.config.set_user_config` | دالة |
| `ابكس_دل_إعداد_فرّغ_إلى_دوتينف_فورمات` | `abx_dl.config.dump_to_dotenv_format` | دالة |
| `ابكس_دل_إعداد_هل_مسار_ليك_ينف_قيمة` | `abx_dl.config.is_path_like_env_value` | دالة |
| `ابكس_دل_إعداد_ونسيت_ديريفيد_إعداد` | `abx_dl.config.unset_derived_config` | دالة |
| `ابكس_دل_إعداد_ونسيت_وسير_إعداد` | `abx_dl.config.unset_user_config` | دالة |
| `ابكس_دل_إعداد_ينسور_افتراضي_بيرسونا_دير` | `abx_dl.config.ensure_default_persona_dir` | دالة |
| `ابكس_دل_اوتبوت_فيليس_اوتبوت_ملف` | `abx_dl.output_files.OutputFile` | دالة |
| `ابكس_دل_اوتبوت_فيليس_اوتبوت_ملف_فروم_مسار` | `abx_dl.output_files.output_file_from_path` | دالة |
| `ابكس_دل_اوتبوت_فيليس_جويس_ميميتيب` | `abx_dl.output_files.guess_mimetype` | دالة |
| `ابكس_دل_اوتبوت_فيليس_سكان_اوتبوت_فيليس` | `abx_dl.output_files.scan_output_files` | دالة |
| `ابكس_دل_بروسيس_وتيلس_اكتب_بيد_ملف_ويث_متيم` | `abx_dl.process_utils.write_pid_file_with_mtime` | دالة |
| `ابكس_دل_بروسيس_وتيلس_اكتب_كمد_ملف` | `abx_dl.process_utils.write_cmd_file` | دالة |
| `ابكس_دل_بروسيس_وتيلس_جراسيفول_كيل_بروسيس` | `abx_dl.process_utils.graceful_kill_process` | دالة |
| `ابكس_دل_بروسيس_وتيلس_جراسيفول_كيل_حسب_بيد_ملف` | `abx_dl.process_utils.graceful_kill_by_pid_file` | دالة |
| `ابكس_دل_بروسيس_وتيلس_ساف_كيل_بروسيس` | `abx_dl.process_utils.safe_kill_process` | دالة |
| `ابكس_دل_بروسيس_وتيلس_فاليدات_بيد_ملف` | `abx_dl.process_utils.validate_pid_file` | دالة |
| `ابكس_دل_بروسيس_وتيلس_هل_بروسيس_اليف` | `abx_dl.process_utils.is_process_alive` | دالة |
| `ابكس_دل_ديبيندينسيس_حمّل_بيناري` | `abx_dl.dependencies.load_binary` | دالة |
| `ابكس_دل_ديبيندينسيس_ينستال_بيناري` | `abx_dl.dependencies.install_binary` | دالة |
| `ابكس_دل_سيرفيسيس_أساس_أساس_سيرفيك` | `abx_dl.services.base.BaseService` | دالة |
| `ابكس_دل_سيرفيسيس_أساس_بلوجين_ويث_ريكويريد_بلوجين_ناميس` | `abx_dl.services.base.plugin_with_required_plugin_names` | دالة |
| `ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك` | `abx_dl.services.archive_result_service.ArchiveResultService` | دالة |
| `ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك_عند_بروسيس_ستداوت_يفينت` | `abx_dl.services.archive_result_service.ArchiveResultService.on_ProcessStdoutEvent` | دالة |
| `ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك_عند_بروسيس_كومبليتيد_يفينت` | `abx_dl.services.archive_result_service.ArchiveResultService.on_ProcessCompletedEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك` | `abx_dl.services.process_service.ProcessService` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_بروسيس_كيل_يفينت` | `abx_dl.services.process_service.ProcessService.on_ProcessKillEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_بروسيس_يفينت` | `abx_dl.services.process_service.ProcessService.on_ProcessEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_كراول_ابورت_يفينت` | `abx_dl.services.process_service.ProcessService.on_CrawlAbortEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_كراول_باوس_يفينت` | `abx_dl.services.process_service.ProcessService.on_CrawlPauseEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_ينتيروبتيد_هوك_برومبت` | `abx_dl.services.process_service.ProcessService.on_InterruptedHookPrompt` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك` | `abx_dl.services.binary_service.BinaryService` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_شاولد_ابورت` | `abx_dl.services.binary_service.BinaryService.should_abort` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بروسيس_ستداوت_يفينت` | `abx_dl.services.binary_service.BinaryService.on_ProcessStdoutEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بيناري_ريكويست_يفينت` | `abx_dl.services.binary_service.BinaryService.on_BinaryRequestEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بيناري_يفينت` | `abx_dl.services.binary_service.BinaryService.on_BinaryEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_كراول_ابورت_يفينت` | `abx_dl.services.binary_service.BinaryService.on_CrawlAbortEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_ينستال_يفينت` | `abx_dl.services.binary_service.BinaryService.on_InstallEvent` | دالة |
| `ابكس_دل_سيرفيسيس_بيناري_سيرفيك_يميتيد_بيناري_ريكورد` | `abx_dl.services.binary_service.EmittedBinaryRecord` | دالة |
| `ابكس_دل_سيرفيسيس_تاج_سيرفيك_تاج_سيرفيك` | `abx_dl.services.tag_service.TagService` | دالة |
| `ابكس_دل_سيرفيسيس_تاج_سيرفيك_تاج_سيرفيك_عند_بروسيس_ستداوت_يفينت` | `abx_dl.services.tag_service.TagService.on_ProcessStdoutEvent` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك` | `abx_dl.services.snapshot_service.SnapshotService` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_أغلق` | `abx_dl.services.snapshot_service.SnapshotService.close` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_شاولد_ابورت` | `abx_dl.services.snapshot_service.SnapshotService.should_abort` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_بروسيس_ستداوت_يفينت` | `abx_dl.services.snapshot_service.SnapshotService.on_ProcessStdoutEvent` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_كلينوب_يفينت` | `abx_dl.services.snapshot_service.SnapshotService.on_SnapshotCleanupEvent` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت` | `abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت_تشيك_كراول_ليميتس` | `abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent__check_crawl_limits` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت_فور_هوك` | `abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent__for_hook` | دالة |
| `ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_كراول_ابورت_يفينت` | `abx_dl.services.snapshot_service.SnapshotService.on_CrawlAbortEvent` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك` | `abx_dl.services.crawl_service.CrawlService` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_شاولد_ابورت` | `abx_dl.services.crawl_service.CrawlService.should_abort` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_ابورت_يفينت` | `abx_dl.services.crawl_service.CrawlService.on_CrawlAbortEvent` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_بدء_يفينت` | `abx_dl.services.crawl_service.CrawlService.on_CrawlStartEvent` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_سيتوب_يفينت` | `abx_dl.services.crawl_service.CrawlService.on_CrawlSetupEvent` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_سيتوب_يفينت_فور_هوك` | `abx_dl.services.crawl_service.CrawlService.on_CrawlSetupEvent__for_hook` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_كلينوب_يفينت` | `abx_dl.services.crawl_service.CrawlService.on_CrawlCleanupEvent` | دالة |
| `ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_يفينت` | `abx_dl.services.crawl_service.CrawlService.on_CrawlEvent` | دالة |
| `ابكس_دل_سيرفيسيس_ماتشين_سيرفيك_ماتشين_سيرفيك` | `abx_dl.services.machine_service.MachineService` | دالة |
| `ابكس_دل_سيرفيسيس_ماتشين_سيرفيك_ماتشين_سيرفيك_عند_ماتشين_يفينت` | `abx_dl.services.machine_service.MachineService.on_MachineEvent` | دالة |
| `ابكس_دل_كلي_افتراضي_جمّع` | `abx_dl.cli.DefaultGroup` | دالة |
| `ابكس_دل_كلي_افتراضي_جمّع_بارس_ارجس` | `abx_dl.cli.DefaultGroup.parse_args` | دالة |
| `ابكس_دل_كلي_افتراضي_جمّع_ريسولف_كوماند` | `abx_dl.cli.DefaultGroup.resolve_command` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI` | `abx_dl.cli.LiveBusUI` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_برينت_سوماري` | `abx_dl.cli.LiveBusUI.print_summary` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_برينت_ينترو` | `abx_dl.cli.LiveBusUI.print_intro` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_ضبط_باوسيد` | `abx_dl.cli.LiveBusUI.set_paused` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_ارتشيف_نتيجة_يفينت` | `abx_dl.cli.LiveBusUI.on_ArchiveResultEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_ستارتيد_يفينت` | `abx_dl.cli.LiveBusUI.on_ProcessStartedEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_ستداوت_يفينت` | `abx_dl.cli.LiveBusUI.on_ProcessStdoutEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_كومبليتيد_يفينت` | `abx_dl.cli.LiveBusUI.on_ProcessCompletedEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_بيناري_ريكويست_يفينت` | `abx_dl.cli.LiveBusUI.on_BinaryRequestEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_بيناري_يفينت` | `abx_dl.cli.LiveBusUI.on_BinaryEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_كراول_باوس_يفينت` | `abx_dl.cli.LiveBusUI.on_CrawlPauseEvent` | دالة |
| `ابكس_دل_كلي_ليف_بوس_UI_عند_كراول_كونترول_يفينت` | `abx_dl.cli.LiveBusUI.on_CrawlControlEvent` | دالة |
| `ابكس_دل_كلي_مين` | `abx_dl.cli.main` | دالة |
| `ابكس_دل_ليميتس_بارس_حجم_ملف_إلى_بايتات` | `abx_dl.limits.parse_filesize_to_bytes` | دالة |
| `ابكس_دل_ليميتس_سنابشوت_ادميسيون` | `abx_dl.limits.SnapshotAdmission` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة` | `abx_dl.limits.CrawlLimitState` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_ادميت_سنابشوت` | `abx_dl.limits.CrawlLimitState.admit_snapshot` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_جلب_إيقاف_ريسون` | `abx_dl.limits.CrawlLimitState.get_stop_reason` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_جلب_سنابشوت_إيقاف_ريسون` | `abx_dl.limits.CrawlLimitState.get_snapshot_stop_reason` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_ريكورد_بروسيس_اوتبوت` | `abx_dl.limits.CrawlLimitState.record_process_output` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_شاولد_يميت_ديسكوفيريد_سنابشوتس` | `abx_dl.limits.CrawlLimitState.should_emit_discovered_snapshots` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_فروم_إعداد` | `abx_dl.limits.CrawlLimitState.from_config` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_فروم_ينف` | `abx_dl.limits.CrawlLimitState.from_env` | دالة |
| `ابكس_دل_ليميتس_كراول_حد_حالة_يملك_ليميتس` | `abx_dl.limits.CrawlLimitState.has_limits` | دالة |
| `ابكس_دل_موديلس_ارتشيف_نتيجة` | `abx_dl.models.ArchiveResult` | دالة |
| `ابكس_دل_موديلس_ارتشيف_نتيجة_إلى_جسونل` | `abx_dl.models.ArchiveResult.to_jsonl` | دالة |
| `ابكس_دل_موديلس_اكتب_جسونل` | `abx_dl.models.write_jsonl` | دالة |
| `ابكس_دل_موديلس_بارس_هوك_فيلينام` | `abx_dl.models.parse_hook_filename` | دالة |
| `ابكس_دل_موديلس_بروسيس` | `abx_dl.models.Process` | دالة |
| `ابكس_دل_موديلس_بروسيس_إلى_جسونل` | `abx_dl.models.Process.to_jsonl` | دالة |
| `ابكس_دل_موديلس_بلوجين` | `abx_dl.models.Plugin` | دالة |
| `ابكس_دل_موديلس_بلوجين_إعداد` | `abx_dl.models.PluginConfig` | دالة |
| `ابكس_دل_موديلس_بلوجين_صفّي_هوكس` | `abx_dl.models.Plugin.filter_hooks` | دالة |
| `ابكس_دل_موديلس_بلوجين_ينف` | `abx_dl.models.PluginEnv` | دالة |
| `ابكس_دل_موديلس_بلوجين_ينف_إلى_ينف` | `abx_dl.models.PluginEnv.to_env` | دالة |
| `ابكس_دل_موديلس_بلوجين_ينف_فروم_إعداد` | `abx_dl.models.PluginEnv.from_config` | دالة |
| `ابكس_دل_موديلس_بلوجينس_ماتشينج_اوتبوت` | `abx_dl.models.plugins_matching_output` | دالة |
| `ابكس_دل_موديلس_تاج` | `abx_dl.models.Tag` | دالة |
| `ابكس_دل_موديلس_تاج_إلى_جسونل` | `abx_dl.models.Tag.to_jsonl` | دالة |
| `ابكس_دل_موديلس_حمّل_بلوجين` | `abx_dl.models.load_plugin` | دالة |
| `ابكس_دل_موديلس_ديسكوفير_بلوجينس` | `abx_dl.models.discover_plugins` | دالة |
| `ابكس_دل_موديلس_ريكويريد_بيناري` | `abx_dl.models.RequiredBinary` | دالة |
| `ابكس_دل_موديلس_سنابشوت` | `abx_dl.models.Snapshot` | دالة |
| `ابكس_دل_موديلس_سنابشوت_إلى_جسونل` | `abx_dl.models.Snapshot.to_jsonl` | دالة |
| `ابكس_دل_موديلس_صفّي_بلوجينس` | `abx_dl.models.filter_plugins` | دالة |
| `ابكس_دل_موديلس_نو_يسو` | `abx_dl.models.now_iso` | دالة |
| `ابكس_دل_موديلس_هوك` | `abx_dl.models.Hook` | دالة |
| `ابكس_دل_موديلس_ويد_7` | `abx_dl.models.uuid7` | دالة |
| `ابكس_دل_هيرتبيت_كراول_هيرتبيت` | `abx_dl.heartbeat.CrawlHeartbeat` | دالة |
| `ابكس_دل_هيرتبيت_كراول_هيرتبيت_إيقاف` | `abx_dl.heartbeat.CrawlHeartbeat.stop` | دالة |
| `ابكس_دل_هيرتبيت_كراول_هيرتبيت_بدء` | `abx_dl.heartbeat.CrawlHeartbeat.start` | دالة |
| `ابكس_دل_ورتشيستراتور_إنشاء_بوس` | `abx_dl.orchestrator.create_bus` | دالة |
| `ابكس_دل_ورتشيستراتور_جلب_بلوجين_مهلة` | `abx_dl.orchestrator.get_plugin_timeout` | دالة |
| `ابكس_دل_ورتشيستراتور_جلب_ينستال_بلوجينس` | `abx_dl.orchestrator.get_install_plugins` | دالة |
| `ابكس_دل_ورتشيستراتور_دونلود` | `abx_dl.orchestrator.download` | دالة |
| `ابكس_دل_ورتشيستراتور_سيتوب_سيرفيسيس` | `abx_dl.orchestrator.setup_services` | دالة |
| `ابكس_دل_ورتشيستراتور_كومبوت_فاس_مهلة` | `abx_dl.orchestrator.compute_phase_timeout` | دالة |
| `ابكس_دل_ورتشيستراتور_كومبوت_ينستال_فاس_مهلة` | `abx_dl.orchestrator.compute_install_phase_timeout` | دالة |
| `ابكس_دل_ورتشيستراتور_ينستال_بلوجينس` | `abx_dl.orchestrator.install_plugins` | دالة |
| `ابكس_دل_يفينتس_ارتشيف_نتيجة_يفينت` | `abx_dl.events.ArchiveResultEvent` | دالة |
| `ابكس_دل_يفينتس_ارتشيف_نتيجة_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ArchiveResultEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بروسيس_ستارتيد_يفينت` | `abx_dl.events.ProcessStartedEvent` | دالة |
| `ابكس_دل_يفينتس_بروسيس_ستارتيد_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ProcessStartedEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بروسيس_ستداوت_يفينت` | `abx_dl.events.ProcessStdoutEvent` | دالة |
| `ابكس_دل_يفينتس_بروسيس_ستداوت_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ProcessStdoutEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بروسيس_كومبليتيد_يفينت` | `abx_dl.events.ProcessCompletedEvent` | دالة |
| `ابكس_دل_يفينتس_بروسيس_كومبليتيد_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ProcessCompletedEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بروسيس_كيل_يفينت` | `abx_dl.events.ProcessKillEvent` | دالة |
| `ابكس_دل_يفينتس_بروسيس_كيل_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ProcessKillEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بروسيس_يفينت` | `abx_dl.events.ProcessEvent` | دالة |
| `ابكس_دل_يفينتس_بروسيس_يفينت_موديل_بوست_ينيت` | `abx_dl.events.ProcessEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بيناري_ريكويست_يفينت` | `abx_dl.events.BinaryRequestEvent` | دالة |
| `ابكس_دل_يفينتس_بيناري_ريكويست_يفينت_موديل_بوست_ينيت` | `abx_dl.events.BinaryRequestEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_بيناري_يفينت` | `abx_dl.events.BinaryEvent` | دالة |
| `ابكس_دل_يفينتس_بيناري_يفينت_موديل_بوست_ينيت` | `abx_dl.events.BinaryEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_تاج_يفينت` | `abx_dl.events.TagEvent` | دالة |
| `ابكس_دل_يفينتس_تاج_يفينت_موديل_بوست_ينيت` | `abx_dl.events.TagEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_سلو_وارنينج_مهلة` | `abx_dl.events.slow_warning_timeout` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_كلينوب_يفينت` | `abx_dl.events.SnapshotCleanupEvent` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_كلينوب_يفينت_موديل_بوست_ينيت` | `abx_dl.events.SnapshotCleanupEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_كومبليتيد_يفينت` | `abx_dl.events.SnapshotCompletedEvent` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_كومبليتيد_يفينت_موديل_بوست_ينيت` | `abx_dl.events.SnapshotCompletedEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_يفينت` | `abx_dl.events.SnapshotEvent` | دالة |
| `ابكس_دل_يفينتس_سنابشوت_يفينت_موديل_بوست_ينيت` | `abx_dl.events.SnapshotEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_ابورت_يفينت` | `abx_dl.events.CrawlAbortEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_ابورت_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlAbortEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_باوس_يفينت` | `abx_dl.events.CrawlPauseEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_باوس_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlPauseEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_بدء_يفينت` | `abx_dl.events.CrawlStartEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_بدء_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlStartEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_ريسوم_اند_إعادة_محاولة_يفينت` | `abx_dl.events.CrawlResumeAndRetryEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_ريسوم_اند_إعادة_محاولة_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlResumeAndRetryEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_ريسوم_اند_سكيب_يفينت` | `abx_dl.events.CrawlResumeAndSkipEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_ريسوم_اند_سكيب_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlResumeAndSkipEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_سيتوب_يفينت` | `abx_dl.events.CrawlSetupEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_سيتوب_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlSetupEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_كلينوب_يفينت` | `abx_dl.events.CrawlCleanupEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_كلينوب_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlCleanupEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_كومبليتيد_يفينت` | `abx_dl.events.CrawlCompletedEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_كومبليتيد_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlCompletedEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_كراول_يفينت` | `abx_dl.events.CrawlEvent` | دالة |
| `ابكس_دل_يفينتس_كراول_يفينت_موديل_بوست_ينيت` | `abx_dl.events.CrawlEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_ماتشين_يفينت` | `abx_dl.events.MachineEvent` | دالة |
| `ابكس_دل_يفينتس_ماتشين_يفينت_موديل_بوست_ينيت` | `abx_dl.events.MachineEvent.model_post_init` | دالة |
| `ابكس_دل_يفينتس_ينستال_يفينت` | `abx_dl.events.InstallEvent` | دالة |
| `ابكس_دل_يفينتس_ينستال_يفينت_موديل_بوست_ينيت` | `abx_dl.events.InstallEvent.model_post_init` | دالة |
| `ابكس_دل_اوتبوت_فيليس_بروكين_سيملينك_سوفيكس` | `abx_dl.output_files.BROKEN_SYMLINK_SUFFIX` | ثابت |
| `ابكس_دل_اوتبوت_فيليس_يكسيكوتابل_BITS` | `abx_dl.output_files.EXECUTABLE_BITS` | ثابت |
| `ابكس_دل_بروسيس_وتيلس_جراسيفول_شوتدون_مهلة` | `abx_dl.process_utils.GRACEFUL_SHUTDOWN_TIMEOUT` | ثابت |
| `ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_بروسيس_EXIT_سكيبيد` | `abx_dl.services.archive_result_service.PROCESS_EXIT_SKIPPED` | ثابت |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_EXIT_سكيبيد` | `abx_dl.services.process_service.PROCESS_EXIT_SKIPPED` | ثابت |
| `ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_ستداوت_POLL_ينتيرفال` | `abx_dl.services.process_service.STDOUT_POLL_INTERVAL` | ثابت |
| `ابكس_دل_كلي_BG_ستارتيد_STYLE` | `abx_dl.cli.BG_STARTED_STYLE` | ثابت |
| `ابكس_دل_كلي_HOME_بريفيكس` | `abx_dl.cli.HOME_PREFIX` | ثابت |
| `ابكس_دل_كلي_SIZE_GREEN_MAX` | `abx_dl.cli.SIZE_GREEN_MAX` | ثابت |
| `ابكس_دل_كلي_SIZE_GREEN_STYLE` | `abx_dl.cli.SIZE_GREEN_STYLE` | ثابت |
| `ابكس_دل_كلي_SIZE_RED_STYLE` | `abx_dl.cli.SIZE_RED_STYLE` | ثابت |
| `ابكس_دل_كلي_SIZE_فلاشينج_MIN` | `abx_dl.cli.SIZE_FLASHING_MIN` | ثابت |
| `ابكس_دل_كلي_SIZE_فلاشينج_STYLE` | `abx_dl.cli.SIZE_FLASHING_STYLE` | ثابت |
| `ابكس_دل_كلي_SIZE_ورانج_MAX` | `abx_dl.cli.SIZE_ORANGE_MAX` | ثابت |
| `ابكس_دل_كلي_SIZE_ورانج_STYLE` | `abx_dl.cli.SIZE_ORANGE_STYLE` | ثابت |
| `ابكس_دل_كلي_SIZE_يلو_MAX` | `abx_dl.cli.SIZE_YELLOW_MAX` | ثابت |
| `ابكس_دل_كلي_SIZE_يلو_STYLE` | `abx_dl.cli.SIZE_YELLOW_STYLE` | ثابت |
| `ابكس_دل_موديلس_ليبراري_فيرسيون` | `abx_dl.models.LIBRARY_VERSION` | ثابت |
| `ابكس_دل_يفينتس_بروسيس_EXIT_سكيبيد` | `abx_dl.events.PROCESS_EXIT_SKIPPED` | ثابت |
