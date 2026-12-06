"""مولّد تلقائياً — مكتبة abx_dl لـ APL.

مكتبة abx_dl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abx_dl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABX_DL_FUNCS = {
    "ابكس_دل_إعداد_بوتستراب_إعداد": "abx_dl.config.BootstrapConfig",
    "ابكس_دل_إعداد_جلب_إعداد": "abx_dl.config.get_config",
    "ابكس_دل_إعداد_جلب_ارتش": "abx_dl.config.get_arch",
    "ابكس_دل_إعداد_جلب_بلوجين_ينف": "abx_dl.config.get_plugin_env",
    "ابكس_دل_إعداد_جلب_ديريفيد_إعداد": "abx_dl.config.get_derived_config",
    "ابكس_دل_إعداد_جلب_ريكويريد_بيناري_ريكويستس": "abx_dl.config.get_required_binary_requests",
    "ابكس_دل_إعداد_جلب_ينيتيال_ينف": "abx_dl.config.get_initial_env",
    "ابكس_دل_إعداد_جلوبال_إعداد": "abx_dl.config.GlobalConfig",
    "ابكس_دل_إعداد_جلوبال_إعداد_ديريف_رونتيم_باثس": "abx_dl.config.GlobalConfig.derive_runtime_paths",
    "ابكس_دل_إعداد_جلوبال_إعداد_فاليدات_تشروم_ساندبوكس": "abx_dl.config.GlobalConfig.validate_chrome_sandbox",
    "ابكس_دل_إعداد_جلوبال_إعداد_يمبتي_وبتيونال_مسار_إلى_لاشيء": "abx_dl.config.GlobalConfig.empty_optional_path_to_none",
    "ابكس_دل_إعداد_حمّل_بلوجين_ستشيما": "abx_dl.config.load_plugin_schema",
    "ابكس_دل_إعداد_رونتيم_إعداد": "abx_dl.config.RuntimeConfig",
    "ابكس_دل_إعداد_ضبط_ديريفيد_إعداد": "abx_dl.config.set_derived_config",
    "ابكس_دل_إعداد_ضبط_وسير_إعداد": "abx_dl.config.set_user_config",
    "ابكس_دل_إعداد_فرّغ_إلى_دوتينف_فورمات": "abx_dl.config.dump_to_dotenv_format",
    "ابكس_دل_إعداد_هل_مسار_ليك_ينف_قيمة": "abx_dl.config.is_path_like_env_value",
    "ابكس_دل_إعداد_ونسيت_ديريفيد_إعداد": "abx_dl.config.unset_derived_config",
    "ابكس_دل_إعداد_ونسيت_وسير_إعداد": "abx_dl.config.unset_user_config",
    "ابكس_دل_إعداد_ينسور_افتراضي_بيرسونا_دير": "abx_dl.config.ensure_default_persona_dir",
    "ابكس_دل_اوتبوت_فيليس_اوتبوت_ملف": "abx_dl.output_files.OutputFile",
    "ابكس_دل_اوتبوت_فيليس_اوتبوت_ملف_فروم_مسار": "abx_dl.output_files.output_file_from_path",
    "ابكس_دل_اوتبوت_فيليس_جويس_ميميتيب": "abx_dl.output_files.guess_mimetype",
    "ابكس_دل_اوتبوت_فيليس_سكان_اوتبوت_فيليس": "abx_dl.output_files.scan_output_files",
    "ابكس_دل_بروسيس_وتيلس_اكتب_بيد_ملف_ويث_متيم": "abx_dl.process_utils.write_pid_file_with_mtime",
    "ابكس_دل_بروسيس_وتيلس_اكتب_كمد_ملف": "abx_dl.process_utils.write_cmd_file",
    "ابكس_دل_بروسيس_وتيلس_جراسيفول_كيل_بروسيس": "abx_dl.process_utils.graceful_kill_process",
    "ابكس_دل_بروسيس_وتيلس_جراسيفول_كيل_حسب_بيد_ملف": "abx_dl.process_utils.graceful_kill_by_pid_file",
    "ابكس_دل_بروسيس_وتيلس_ساف_كيل_بروسيس": "abx_dl.process_utils.safe_kill_process",
    "ابكس_دل_بروسيس_وتيلس_فاليدات_بيد_ملف": "abx_dl.process_utils.validate_pid_file",
    "ابكس_دل_بروسيس_وتيلس_هل_بروسيس_اليف": "abx_dl.process_utils.is_process_alive",
    "ابكس_دل_ديبيندينسيس_حمّل_بيناري": "abx_dl.dependencies.load_binary",
    "ابكس_دل_ديبيندينسيس_ينستال_بيناري": "abx_dl.dependencies.install_binary",
    "ابكس_دل_سيرفيسيس_أساس_أساس_سيرفيك": "abx_dl.services.base.BaseService",
    "ابكس_دل_سيرفيسيس_أساس_بلوجين_ويث_ريكويريد_بلوجين_ناميس": "abx_dl.services.base.plugin_with_required_plugin_names",
    "ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك": "abx_dl.services.archive_result_service.ArchiveResultService",
    "ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك_عند_بروسيس_ستداوت_يفينت": "abx_dl.services.archive_result_service.ArchiveResultService.on_ProcessStdoutEvent",
    "ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_ارتشيف_نتيجة_سيرفيك_عند_بروسيس_كومبليتيد_يفينت": "abx_dl.services.archive_result_service.ArchiveResultService.on_ProcessCompletedEvent",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك": "abx_dl.services.process_service.ProcessService",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_بروسيس_كيل_يفينت": "abx_dl.services.process_service.ProcessService.on_ProcessKillEvent",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_بروسيس_يفينت": "abx_dl.services.process_service.ProcessService.on_ProcessEvent",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_كراول_ابورت_يفينت": "abx_dl.services.process_service.ProcessService.on_CrawlAbortEvent",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_كراول_باوس_يفينت": "abx_dl.services.process_service.ProcessService.on_CrawlPauseEvent",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_سيرفيك_عند_ينتيروبتيد_هوك_برومبت": "abx_dl.services.process_service.ProcessService.on_InterruptedHookPrompt",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك": "abx_dl.services.binary_service.BinaryService",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_شاولد_ابورت": "abx_dl.services.binary_service.BinaryService.should_abort",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بروسيس_ستداوت_يفينت": "abx_dl.services.binary_service.BinaryService.on_ProcessStdoutEvent",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بيناري_ريكويست_يفينت": "abx_dl.services.binary_service.BinaryService.on_BinaryRequestEvent",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_بيناري_يفينت": "abx_dl.services.binary_service.BinaryService.on_BinaryEvent",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_كراول_ابورت_يفينت": "abx_dl.services.binary_service.BinaryService.on_CrawlAbortEvent",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_بيناري_سيرفيك_عند_ينستال_يفينت": "abx_dl.services.binary_service.BinaryService.on_InstallEvent",
    "ابكس_دل_سيرفيسيس_بيناري_سيرفيك_يميتيد_بيناري_ريكورد": "abx_dl.services.binary_service.EmittedBinaryRecord",
    "ابكس_دل_سيرفيسيس_تاج_سيرفيك_تاج_سيرفيك": "abx_dl.services.tag_service.TagService",
    "ابكس_دل_سيرفيسيس_تاج_سيرفيك_تاج_سيرفيك_عند_بروسيس_ستداوت_يفينت": "abx_dl.services.tag_service.TagService.on_ProcessStdoutEvent",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك": "abx_dl.services.snapshot_service.SnapshotService",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_أغلق": "abx_dl.services.snapshot_service.SnapshotService.close",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_شاولد_ابورت": "abx_dl.services.snapshot_service.SnapshotService.should_abort",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_بروسيس_ستداوت_يفينت": "abx_dl.services.snapshot_service.SnapshotService.on_ProcessStdoutEvent",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_كلينوب_يفينت": "abx_dl.services.snapshot_service.SnapshotService.on_SnapshotCleanupEvent",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت": "abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت_تشيك_كراول_ليميتس": "abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent__check_crawl_limits",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_سنابشوت_يفينت_فور_هوك": "abx_dl.services.snapshot_service.SnapshotService.on_SnapshotEvent__for_hook",
    "ابكس_دل_سيرفيسيس_سنابشوت_سيرفيك_سنابشوت_سيرفيك_عند_كراول_ابورت_يفينت": "abx_dl.services.snapshot_service.SnapshotService.on_CrawlAbortEvent",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك": "abx_dl.services.crawl_service.CrawlService",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_شاولد_ابورت": "abx_dl.services.crawl_service.CrawlService.should_abort",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_ابورت_يفينت": "abx_dl.services.crawl_service.CrawlService.on_CrawlAbortEvent",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_بدء_يفينت": "abx_dl.services.crawl_service.CrawlService.on_CrawlStartEvent",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_سيتوب_يفينت": "abx_dl.services.crawl_service.CrawlService.on_CrawlSetupEvent",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_سيتوب_يفينت_فور_هوك": "abx_dl.services.crawl_service.CrawlService.on_CrawlSetupEvent__for_hook",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_كلينوب_يفينت": "abx_dl.services.crawl_service.CrawlService.on_CrawlCleanupEvent",
    "ابكس_دل_سيرفيسيس_كراول_سيرفيك_كراول_سيرفيك_عند_كراول_يفينت": "abx_dl.services.crawl_service.CrawlService.on_CrawlEvent",
    "ابكس_دل_سيرفيسيس_ماتشين_سيرفيك_ماتشين_سيرفيك": "abx_dl.services.machine_service.MachineService",
    "ابكس_دل_سيرفيسيس_ماتشين_سيرفيك_ماتشين_سيرفيك_عند_ماتشين_يفينت": "abx_dl.services.machine_service.MachineService.on_MachineEvent",
    "ابكس_دل_كلي_افتراضي_جمّع": "abx_dl.cli.DefaultGroup",
    "ابكس_دل_كلي_افتراضي_جمّع_بارس_ارجس": "abx_dl.cli.DefaultGroup.parse_args",
    "ابكس_دل_كلي_افتراضي_جمّع_ريسولف_كوماند": "abx_dl.cli.DefaultGroup.resolve_command",
    "ابكس_دل_كلي_ليف_بوس_UI": "abx_dl.cli.LiveBusUI",
    "ابكس_دل_كلي_ليف_بوس_UI_برينت_سوماري": "abx_dl.cli.LiveBusUI.print_summary",
    "ابكس_دل_كلي_ليف_بوس_UI_برينت_ينترو": "abx_dl.cli.LiveBusUI.print_intro",
    "ابكس_دل_كلي_ليف_بوس_UI_ضبط_باوسيد": "abx_dl.cli.LiveBusUI.set_paused",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_ارتشيف_نتيجة_يفينت": "abx_dl.cli.LiveBusUI.on_ArchiveResultEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_ستارتيد_يفينت": "abx_dl.cli.LiveBusUI.on_ProcessStartedEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_ستداوت_يفينت": "abx_dl.cli.LiveBusUI.on_ProcessStdoutEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_بروسيس_كومبليتيد_يفينت": "abx_dl.cli.LiveBusUI.on_ProcessCompletedEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_بيناري_ريكويست_يفينت": "abx_dl.cli.LiveBusUI.on_BinaryRequestEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_بيناري_يفينت": "abx_dl.cli.LiveBusUI.on_BinaryEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_كراول_باوس_يفينت": "abx_dl.cli.LiveBusUI.on_CrawlPauseEvent",
    "ابكس_دل_كلي_ليف_بوس_UI_عند_كراول_كونترول_يفينت": "abx_dl.cli.LiveBusUI.on_CrawlControlEvent",
    "ابكس_دل_كلي_مين": "abx_dl.cli.main",
    "ابكس_دل_ليميتس_بارس_حجم_ملف_إلى_بايتات": "abx_dl.limits.parse_filesize_to_bytes",
    "ابكس_دل_ليميتس_سنابشوت_ادميسيون": "abx_dl.limits.SnapshotAdmission",
    "ابكس_دل_ليميتس_كراول_حد_حالة": "abx_dl.limits.CrawlLimitState",
    "ابكس_دل_ليميتس_كراول_حد_حالة_ادميت_سنابشوت": "abx_dl.limits.CrawlLimitState.admit_snapshot",
    "ابكس_دل_ليميتس_كراول_حد_حالة_جلب_إيقاف_ريسون": "abx_dl.limits.CrawlLimitState.get_stop_reason",
    "ابكس_دل_ليميتس_كراول_حد_حالة_جلب_سنابشوت_إيقاف_ريسون": "abx_dl.limits.CrawlLimitState.get_snapshot_stop_reason",
    "ابكس_دل_ليميتس_كراول_حد_حالة_ريكورد_بروسيس_اوتبوت": "abx_dl.limits.CrawlLimitState.record_process_output",
    "ابكس_دل_ليميتس_كراول_حد_حالة_شاولد_يميت_ديسكوفيريد_سنابشوتس": "abx_dl.limits.CrawlLimitState.should_emit_discovered_snapshots",
    "ابكس_دل_ليميتس_كراول_حد_حالة_فروم_إعداد": "abx_dl.limits.CrawlLimitState.from_config",
    "ابكس_دل_ليميتس_كراول_حد_حالة_فروم_ينف": "abx_dl.limits.CrawlLimitState.from_env",
    "ابكس_دل_ليميتس_كراول_حد_حالة_يملك_ليميتس": "abx_dl.limits.CrawlLimitState.has_limits",
    "ابكس_دل_موديلس_ارتشيف_نتيجة": "abx_dl.models.ArchiveResult",
    "ابكس_دل_موديلس_ارتشيف_نتيجة_إلى_جسونل": "abx_dl.models.ArchiveResult.to_jsonl",
    "ابكس_دل_موديلس_اكتب_جسونل": "abx_dl.models.write_jsonl",
    "ابكس_دل_موديلس_بارس_هوك_فيلينام": "abx_dl.models.parse_hook_filename",
    "ابكس_دل_موديلس_بروسيس": "abx_dl.models.Process",
    "ابكس_دل_موديلس_بروسيس_إلى_جسونل": "abx_dl.models.Process.to_jsonl",
    "ابكس_دل_موديلس_بلوجين": "abx_dl.models.Plugin",
    "ابكس_دل_موديلس_بلوجين_إعداد": "abx_dl.models.PluginConfig",
    "ابكس_دل_موديلس_بلوجين_صفّي_هوكس": "abx_dl.models.Plugin.filter_hooks",
    "ابكس_دل_موديلس_بلوجين_ينف": "abx_dl.models.PluginEnv",
    "ابكس_دل_موديلس_بلوجين_ينف_إلى_ينف": "abx_dl.models.PluginEnv.to_env",
    "ابكس_دل_موديلس_بلوجين_ينف_فروم_إعداد": "abx_dl.models.PluginEnv.from_config",
    "ابكس_دل_موديلس_بلوجينس_ماتشينج_اوتبوت": "abx_dl.models.plugins_matching_output",
    "ابكس_دل_موديلس_تاج": "abx_dl.models.Tag",
    "ابكس_دل_موديلس_تاج_إلى_جسونل": "abx_dl.models.Tag.to_jsonl",
    "ابكس_دل_موديلس_حمّل_بلوجين": "abx_dl.models.load_plugin",
    "ابكس_دل_موديلس_ديسكوفير_بلوجينس": "abx_dl.models.discover_plugins",
    "ابكس_دل_موديلس_ريكويريد_بيناري": "abx_dl.models.RequiredBinary",
    "ابكس_دل_موديلس_سنابشوت": "abx_dl.models.Snapshot",
    "ابكس_دل_موديلس_سنابشوت_إلى_جسونل": "abx_dl.models.Snapshot.to_jsonl",
    "ابكس_دل_موديلس_صفّي_بلوجينس": "abx_dl.models.filter_plugins",
    "ابكس_دل_موديلس_نو_يسو": "abx_dl.models.now_iso",
    "ابكس_دل_موديلس_هوك": "abx_dl.models.Hook",
    "ابكس_دل_موديلس_ويد_7": "abx_dl.models.uuid7",
    "ابكس_دل_هيرتبيت_كراول_هيرتبيت": "abx_dl.heartbeat.CrawlHeartbeat",
    "ابكس_دل_هيرتبيت_كراول_هيرتبيت_إيقاف": "abx_dl.heartbeat.CrawlHeartbeat.stop",
    "ابكس_دل_هيرتبيت_كراول_هيرتبيت_بدء": "abx_dl.heartbeat.CrawlHeartbeat.start",
    "ابكس_دل_ورتشيستراتور_إنشاء_بوس": "abx_dl.orchestrator.create_bus",
    "ابكس_دل_ورتشيستراتور_جلب_بلوجين_مهلة": "abx_dl.orchestrator.get_plugin_timeout",
    "ابكس_دل_ورتشيستراتور_جلب_ينستال_بلوجينس": "abx_dl.orchestrator.get_install_plugins",
    "ابكس_دل_ورتشيستراتور_دونلود": "abx_dl.orchestrator.download",
    "ابكس_دل_ورتشيستراتور_سيتوب_سيرفيسيس": "abx_dl.orchestrator.setup_services",
    "ابكس_دل_ورتشيستراتور_كومبوت_فاس_مهلة": "abx_dl.orchestrator.compute_phase_timeout",
    "ابكس_دل_ورتشيستراتور_كومبوت_ينستال_فاس_مهلة": "abx_dl.orchestrator.compute_install_phase_timeout",
    "ابكس_دل_ورتشيستراتور_ينستال_بلوجينس": "abx_dl.orchestrator.install_plugins",
    "ابكس_دل_يفينتس_ارتشيف_نتيجة_يفينت": "abx_dl.events.ArchiveResultEvent",
    "ابكس_دل_يفينتس_ارتشيف_نتيجة_يفينت_موديل_بوست_ينيت": "abx_dl.events.ArchiveResultEvent.model_post_init",
    "ابكس_دل_يفينتس_بروسيس_ستارتيد_يفينت": "abx_dl.events.ProcessStartedEvent",
    "ابكس_دل_يفينتس_بروسيس_ستارتيد_يفينت_موديل_بوست_ينيت": "abx_dl.events.ProcessStartedEvent.model_post_init",
    "ابكس_دل_يفينتس_بروسيس_ستداوت_يفينت": "abx_dl.events.ProcessStdoutEvent",
    "ابكس_دل_يفينتس_بروسيس_ستداوت_يفينت_موديل_بوست_ينيت": "abx_dl.events.ProcessStdoutEvent.model_post_init",
    "ابكس_دل_يفينتس_بروسيس_كومبليتيد_يفينت": "abx_dl.events.ProcessCompletedEvent",
    "ابكس_دل_يفينتس_بروسيس_كومبليتيد_يفينت_موديل_بوست_ينيت": "abx_dl.events.ProcessCompletedEvent.model_post_init",
    "ابكس_دل_يفينتس_بروسيس_كيل_يفينت": "abx_dl.events.ProcessKillEvent",
    "ابكس_دل_يفينتس_بروسيس_كيل_يفينت_موديل_بوست_ينيت": "abx_dl.events.ProcessKillEvent.model_post_init",
    "ابكس_دل_يفينتس_بروسيس_يفينت": "abx_dl.events.ProcessEvent",
    "ابكس_دل_يفينتس_بروسيس_يفينت_موديل_بوست_ينيت": "abx_dl.events.ProcessEvent.model_post_init",
    "ابكس_دل_يفينتس_بيناري_ريكويست_يفينت": "abx_dl.events.BinaryRequestEvent",
    "ابكس_دل_يفينتس_بيناري_ريكويست_يفينت_موديل_بوست_ينيت": "abx_dl.events.BinaryRequestEvent.model_post_init",
    "ابكس_دل_يفينتس_بيناري_يفينت": "abx_dl.events.BinaryEvent",
    "ابكس_دل_يفينتس_بيناري_يفينت_موديل_بوست_ينيت": "abx_dl.events.BinaryEvent.model_post_init",
    "ابكس_دل_يفينتس_تاج_يفينت": "abx_dl.events.TagEvent",
    "ابكس_دل_يفينتس_تاج_يفينت_موديل_بوست_ينيت": "abx_dl.events.TagEvent.model_post_init",
    "ابكس_دل_يفينتس_سلو_وارنينج_مهلة": "abx_dl.events.slow_warning_timeout",
    "ابكس_دل_يفينتس_سنابشوت_كلينوب_يفينت": "abx_dl.events.SnapshotCleanupEvent",
    "ابكس_دل_يفينتس_سنابشوت_كلينوب_يفينت_موديل_بوست_ينيت": "abx_dl.events.SnapshotCleanupEvent.model_post_init",
    "ابكس_دل_يفينتس_سنابشوت_كومبليتيد_يفينت": "abx_dl.events.SnapshotCompletedEvent",
    "ابكس_دل_يفينتس_سنابشوت_كومبليتيد_يفينت_موديل_بوست_ينيت": "abx_dl.events.SnapshotCompletedEvent.model_post_init",
    "ابكس_دل_يفينتس_سنابشوت_يفينت": "abx_dl.events.SnapshotEvent",
    "ابكس_دل_يفينتس_سنابشوت_يفينت_موديل_بوست_ينيت": "abx_dl.events.SnapshotEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_ابورت_يفينت": "abx_dl.events.CrawlAbortEvent",
    "ابكس_دل_يفينتس_كراول_ابورت_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlAbortEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_باوس_يفينت": "abx_dl.events.CrawlPauseEvent",
    "ابكس_دل_يفينتس_كراول_باوس_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlPauseEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_بدء_يفينت": "abx_dl.events.CrawlStartEvent",
    "ابكس_دل_يفينتس_كراول_بدء_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlStartEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_ريسوم_اند_إعادة_محاولة_يفينت": "abx_dl.events.CrawlResumeAndRetryEvent",
    "ابكس_دل_يفينتس_كراول_ريسوم_اند_إعادة_محاولة_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlResumeAndRetryEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_ريسوم_اند_سكيب_يفينت": "abx_dl.events.CrawlResumeAndSkipEvent",
    "ابكس_دل_يفينتس_كراول_ريسوم_اند_سكيب_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlResumeAndSkipEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_سيتوب_يفينت": "abx_dl.events.CrawlSetupEvent",
    "ابكس_دل_يفينتس_كراول_سيتوب_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlSetupEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_كلينوب_يفينت": "abx_dl.events.CrawlCleanupEvent",
    "ابكس_دل_يفينتس_كراول_كلينوب_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlCleanupEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_كومبليتيد_يفينت": "abx_dl.events.CrawlCompletedEvent",
    "ابكس_دل_يفينتس_كراول_كومبليتيد_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlCompletedEvent.model_post_init",
    "ابكس_دل_يفينتس_كراول_يفينت": "abx_dl.events.CrawlEvent",
    "ابكس_دل_يفينتس_كراول_يفينت_موديل_بوست_ينيت": "abx_dl.events.CrawlEvent.model_post_init",
    "ابكس_دل_يفينتس_ماتشين_يفينت": "abx_dl.events.MachineEvent",
    "ابكس_دل_يفينتس_ماتشين_يفينت_موديل_بوست_ينيت": "abx_dl.events.MachineEvent.model_post_init",
    "ابكس_دل_يفينتس_ينستال_يفينت": "abx_dl.events.InstallEvent",
    "ابكس_دل_يفينتس_ينستال_يفينت_موديل_بوست_ينيت": "abx_dl.events.InstallEvent.model_post_init",
}

ABX_DL_CONSTS = {
    "ابكس_دل_اوتبوت_فيليس_بروكين_سيملينك_سوفيكس": "abx_dl.output_files.BROKEN_SYMLINK_SUFFIX",
    "ابكس_دل_اوتبوت_فيليس_يكسيكوتابل_BITS": "abx_dl.output_files.EXECUTABLE_BITS",
    "ابكس_دل_بروسيس_وتيلس_جراسيفول_شوتدون_مهلة": "abx_dl.process_utils.GRACEFUL_SHUTDOWN_TIMEOUT",
    "ابكس_دل_سيرفيسيس_ارتشيف_نتيجة_سيرفيك_بروسيس_EXIT_سكيبيد": "abx_dl.services.archive_result_service.PROCESS_EXIT_SKIPPED",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_بروسيس_EXIT_سكيبيد": "abx_dl.services.process_service.PROCESS_EXIT_SKIPPED",
    "ابكس_دل_سيرفيسيس_بروسيس_سيرفيك_ستداوت_POLL_ينتيرفال": "abx_dl.services.process_service.STDOUT_POLL_INTERVAL",
    "ابكس_دل_كلي_BG_ستارتيد_STYLE": "abx_dl.cli.BG_STARTED_STYLE",
    "ابكس_دل_كلي_HOME_بريفيكس": "abx_dl.cli.HOME_PREFIX",
    "ابكس_دل_كلي_SIZE_GREEN_MAX": "abx_dl.cli.SIZE_GREEN_MAX",
    "ابكس_دل_كلي_SIZE_GREEN_STYLE": "abx_dl.cli.SIZE_GREEN_STYLE",
    "ابكس_دل_كلي_SIZE_RED_STYLE": "abx_dl.cli.SIZE_RED_STYLE",
    "ابكس_دل_كلي_SIZE_فلاشينج_MIN": "abx_dl.cli.SIZE_FLASHING_MIN",
    "ابكس_دل_كلي_SIZE_فلاشينج_STYLE": "abx_dl.cli.SIZE_FLASHING_STYLE",
    "ابكس_دل_كلي_SIZE_ورانج_MAX": "abx_dl.cli.SIZE_ORANGE_MAX",
    "ابكس_دل_كلي_SIZE_ورانج_STYLE": "abx_dl.cli.SIZE_ORANGE_STYLE",
    "ابكس_دل_كلي_SIZE_يلو_MAX": "abx_dl.cli.SIZE_YELLOW_MAX",
    "ابكس_دل_كلي_SIZE_يلو_STYLE": "abx_dl.cli.SIZE_YELLOW_STYLE",
    "ابكس_دل_موديلس_ليبراري_فيرسيون": "abx_dl.models.LIBRARY_VERSION",
    "ابكس_دل_يفينتس_بروسيس_EXIT_سكيبيد": "abx_dl.events.PROCESS_EXIT_SKIPPED",
}

IMPORT_MODULES = ['abx_dl', 'abx_dl.cli', 'abx_dl.config', 'abx_dl.dependencies', 'abx_dl.events', 'abx_dl.heartbeat', 'abx_dl.limits', 'abx_dl.models', 'abx_dl.orchestrator', 'abx_dl.output_files', 'abx_dl.process_utils', 'abx_dl.services.archive_result_service', 'abx_dl.services.base', 'abx_dl.services.binary_service', 'abx_dl.services.crawl_service', 'abx_dl.services.machine_service', 'abx_dl.services.process_service', 'abx_dl.services.snapshot_service', 'abx_dl.services.tag_service']
IMPORT_CHECK = r"(?<![\w.])(?:abx_dl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABX_DL_HELP = [
    "# abx_dl - مكتبة abx_dl للغة APL",
]

_ABX_DL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abx_dl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABX_DL_CONSTS:
        return ABX_DL_CONSTS[word]
    if word in ABX_DL_FUNCS:
        return ABX_DL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABX_DL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABX_DL_TOKEN.sub(_abx_dl_replace, text)
