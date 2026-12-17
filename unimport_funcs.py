"""مولّد تلقائياً — مكتبة unimport لـ APL.

مكتبة unimport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unimport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNIMPORT_FUNCS = {
    "ونيمبورت_إعداد_إعداد": "unimport.config.Config",
    "ونيمبورت_إعداد_إعداد_بويلد": "unimport.config.Config.build",
    "ونيمبورت_إعداد_إعداد_جلب_باثس": "unimport.config.Config.get_paths",
    "ونيمبورت_إعداد_إعداد_جلب_جوبس": "unimport.config.Config.get_jobs",
    "ونيمبورت_إعداد_إعداد_جلب_كولور_تشويسيس": "unimport.config.Config.get_color_choices",
    "ونيمبورت_إعداد_إعداد_نورماليز_بير_ملف_يجنوريس": "unimport.config.Config.normalize_per_file_ignores",
    "ونيمبورت_إعداد_إعداد_هل_وس_كولور": "unimport.config.Config.is_use_color",
    "ونيمبورت_إعداد_إعداد_هل_يجنوريد_يمبورت": "unimport.config.Config.is_ignored_import",
    "ونيمبورت_إعداد_بارس_إعداد": "unimport.config.ParseConfig",
    "ونيمبورت_إعداد_بارس_إعداد_بارس": "unimport.config.ParseConfig.parse",
    "ونيمبورت_إعداد_بارس_إعداد_بارس_ارجس": "unimport.config.ParseConfig.parse_args",
    "ونيمبورت_إعداد_بارس_إعداد_بارس_تومل": "unimport.config.ParseConfig.parse_toml",
    "ونيمبورت_إعداد_بارس_إعداد_بارس_كفج": "unimport.config.ParseConfig.parse_cfg",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير": "unimport.analyzers.name.NameAnalyzer",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_اربط_فيسيت": "unimport.analyzers.name.NameAnalyzer.join_visit",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_ترافيرس": "unimport.analyzers.name.NameAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اتريبوت": "unimport.analyzers.name.NameAnalyzer.visit_Attribute",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_ارج": "unimport.analyzers.name.NameAnalyzer.visit_arg",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_استدعاء": "unimport.analyzers.name.NameAnalyzer.visit_Call",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسم": "unimport.analyzers.name.NameAnalyzer.visit_Name",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسيجن": "unimport.analyzers.name.NameAnalyzer.visit_Assign",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "unimport.analyzers.name.NameAnalyzer.visit_AsyncFunctionDef",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_سوبسكريبت": "unimport.analyzers.name.NameAnalyzer.visit_Subscript",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_فونكتيون_ديف": "unimport.analyzers.name.NameAnalyzer.visit_FunctionDef",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_كلاس_ديف": "unimport.analyzers.name.NameAnalyzer.visit_ClassDef",
    "ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_كونستانت": "unimport.analyzers.name.NameAnalyzer.visit_Constant",
    "ونيمبورت_اناليزيرس_ديكاراتورس_جينيريك_فيسيت": "unimport.analyzers.decarators.generic_visit",
    "ونيمبورت_اناليزيرس_ديكاراتورس_سكيب_يمبورت": "unimport.analyzers.decarators.skip_import",
    "ونيمبورت_اناليزيرس_ديكاراتورس_هل_سكيب_كومينت": "unimport.analyzers.decarators.is_skip_comment",
    "ونيمبورت_اناليزيرس_مين_مين_اناليزير": "unimport.analyzers.main.MainAnalyzer",
    "ونيمبورت_اناليزيرس_مين_مين_اناليزير_امسح": "unimport.analyzers.main.MainAnalyzer.clear",
    "ونيمبورت_اناليزيرس_مين_مين_اناليزير_ترافيرس": "unimport.analyzers.main.MainAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_مين_مين_اناليزير_سكيب_ملف": "unimport.analyzers.main.MainAnalyzer.skip_file",
    "ونيمبورت_اناليزيرس_وتيلس_أول_بارينت_طابق": "unimport.analyzers.utils.first_parent_match",
    "ونيمبورت_اناليزيرس_وتيلس_جلب_بارينتس": "unimport.analyzers.utils.get_parents",
    "ونيمبورت_اناليزيرس_وتيلس_جلب_ديفينيد_ناميس": "unimport.analyzers.utils.get_defined_names",
    "ونيمبورت_اناليزيرس_وتيلس_ضبط_تري_بارينتس": "unimport.analyzers.utils.set_tree_parents",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير": "unimport.analyzers.import_statement.ImportAnalyzer",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_ترافيرس": "unimport.analyzers.import_statement.ImportAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_جلب_سوجيستيونس": "unimport.analyzers.import_statement.ImportAnalyzer.get_suggestions",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "unimport.analyzers.import_statement.ImportAnalyzer.visit_AsyncFunctionDef",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_تري": "unimport.analyzers.import_statement.ImportAnalyzer.visit_Try",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_تري_ستار": "unimport.analyzers.import_statement.ImportAnalyzer.visit_TryStar",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_ديف": "unimport.analyzers.import_statement.ImportAnalyzer.visit_def",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_فونكتيون_ديف": "unimport.analyzers.import_statement.ImportAnalyzer.visit_FunctionDef",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_كلاس_ديف": "unimport.analyzers.import_statement.ImportAnalyzer.visit_ClassDef",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يف": "unimport.analyzers.import_statement.ImportAnalyzer.visit_If",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يمبورت": "unimport.analyzers.import_statement.ImportAnalyzer.visit_Import",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يمبورت_فروم": "unimport.analyzers.import_statement.ImportAnalyzer.visit_ImportFrom",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_هل_يف_ديسباتش": "unimport.analyzers.import_statement.ImportAnalyzer.is_if_dispatch",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_هل_يكسبليسيت_ريكسبورت": "unimport.analyzers.import_statement.ImportAnalyzer.is_explicit_reexport",
    "ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_يجيت_يمبورتابل_اسم": "unimport.analyzers.import_statement.ImportAnalyzer.iget_importable_name",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير": "unimport.analyzers.importable.SuggestionNameAnalyzer",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_ترافيرس": "unimport.analyzers.importable.SuggestionNameAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_اسيجن": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_Assign",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_AsyncFunctionDef",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_ديف": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_def",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_فونكتيون_ديف": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_FunctionDef",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_كلاس_ديف": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_ClassDef",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_يمبورت": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_Import",
    "ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_يمبورت_فروم": "unimport.analyzers.importable.SuggestionNameAnalyzer.visit_ImportFrom",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير": "unimport.analyzers.importable.ImportableNameAnalyzer",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_ترافيرس": "unimport.analyzers.importable.ImportableNameAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_اسيجن": "unimport.analyzers.importable.ImportableNameAnalyzer.visit_Assign",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_ان_اسيجن": "unimport.analyzers.importable.ImportableNameAnalyzer.visit_AnnAssign",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_اوج_اسيجن": "unimport.analyzers.importable.ImportableNameAnalyzer.visit_AugAssign",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_يكسبر": "unimport.analyzers.importable.ImportableNameAnalyzer.visit_Expr",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_ترافيرس": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.traverse",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_اسينك_فونكتيون_ديف": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_AsyncFunctionDef",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_ديف": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_def",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_فونكتيون_ديف": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_FunctionDef",
    "ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_كلاس_ديف": "unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_ClassDef",
    "ونيمبورت_ريفاكتور_ريفاكتور_نص": "unimport.refactor.refactor_string",
    "ونيمبورت_ستاتيمينت_اسم": "unimport.statement.Name",
    "ونيمبورت_ستاتيمينت_اسم_امسح": "unimport.statement.Name.clear",
    "ونيمبورت_ستاتيمينت_اسم_ريجيستير": "unimport.statement.Name.register",
    "ونيمبورت_ستاتيمينت_اسم_طابق": "unimport.statement.Name.match",
    "ونيمبورت_ستاتيمينت_اسم_طابق_2": "unimport.statement.Name.match_2",
    "ونيمبورت_ستاتيمينت_سكوب": "unimport.statement.Scope",
    "ونيمبورت_ستاتيمينت_سكوب_أضف_جلوبال_سكوب": "unimport.statement.Scope.add_global_scope",
    "ونيمبورت_ستاتيمينت_سكوب_أضف_كورينت_سكوب": "unimport.statement.Scope.add_current_scope",
    "ونيمبورت_ستاتيمينت_سكوب_احذف_كورينت_سكوب": "unimport.statement.Scope.remove_current_scope",
    "ونيمبورت_ستاتيمينت_سكوب_امسح": "unimport.statement.Scope.clear",
    "ونيمبورت_ستاتيمينت_سكوب_جلب_بريفياوس_سكوب": "unimport.statement.Scope.get_previous_scope",
    "ونيمبورت_ستاتيمينت_سكوب_جلب_جلوبال_سكوب": "unimport.statement.Scope.get_global_scope",
    "ونيمبورت_ستاتيمينت_سكوب_جلب_سكوب_حسب_كورينت_نود": "unimport.statement.Scope.get_scope_by_current_node",
    "ونيمبورت_ستاتيمينت_سكوب_جلب_كورينت_سكوب": "unimport.statement.Scope.get_current_scope",
    "ونيمبورت_ستاتيمينت_سكوب_ريجيستير": "unimport.statement.Scope.register",
    "ونيمبورت_ستاتيمينت_يمبورت": "unimport.statement.Import",
    "ونيمبورت_ستاتيمينت_يمبورت_امسح": "unimport.statement.Import.clear",
    "ونيمبورت_ستاتيمينت_يمبورت_جلب_ونوسيد_يمبورتس": "unimport.statement.Import.get_unused_imports",
    "ونيمبورت_ستاتيمينت_يمبورت_ريجيستير": "unimport.statement.Import.register",
    "ونيمبورت_ستاتيمينت_يمبورت_طابق_نيريست_دوبليكات_يمبورت": "unimport.statement.Import.match_nearest_duplicate_import",
    "ونيمبورت_ستاتيمينت_يمبورت_فروم": "unimport.statement.ImportFrom",
    "ونيمبورت_ستاتيمينت_يمبورت_فروم_ريجيستير": "unimport.statement.ImportFrom.register",
    "ونيمبورت_ستاتيمينت_يمبورت_فروم_هل_طابق_سوب_باكاجيس": "unimport.statement.ImportFrom.is_match_sub_packages",
    "ونيمبورت_ستاتيمينت_يمبورت_هل_طابق_سوب_باكاجيس": "unimport.statement.Import.is_match_sub_packages",
    "ونيمبورت_ستاتيمينت_يمبورت_هل_وسيد": "unimport.statement.Import.is_used",
    "ونيمبورت_كولور_بينت": "unimport.color.paint",
    "ونيمبورت_كولور_فرق": "unimport.color.difference",
    "ونيمبورت_كوماندس_بارسير_جينيرات_بارسير": "unimport.commands.parser.generate_parser",
    "ونيمبورت_كوماندس_خيارات_أضف_إعداد_خيار": "unimport.commands.options.add_config_option",
    "ونيمبورت_كوماندس_خيارات_أضف_احذف_خيار": "unimport.commands.options.add_remove_option",
    "ونيمبورت_كوماندس_خيارات_أضف_استثناء_خيار": "unimport.commands.options.add_exclude_option",
    "ونيمبورت_كوماندس_خيارات_أضف_بيرميسيون_خيار": "unimport.commands.options.add_permission_option",
    "ونيمبورت_كوماندس_خيارات_أضف_تشيك_خيار": "unimport.commands.options.add_check_option",
    "ونيمبورت_كوماندس_خيارات_أضف_تضمين_خيار": "unimport.commands.options.add_include_option",
    "ونيمبورت_كوماندس_خيارات_أضف_تضمين_ستار_يمبورت_خيار": "unimport.commands.options.add_include_star_import_option",
    "ونيمبورت_كوماندس_خيارات_أضف_جوبس_خيار": "unimport.commands.options.add_jobs_option",
    "ونيمبورت_كوماندس_خيارات_أضف_جيتيجنور_خيار": "unimport.commands.options.add_gitignore_option",
    "ونيمبورت_كوماندس_خيارات_أضف_ديسابل_اوتو_ديسكوفيري_إعداد_خيار": "unimport.commands.options.add_disable_auto_discovery_config_option",
    "ونيمبورت_كوماندس_خيارات_أضف_ديف_خيار": "unimport.commands.options.add_diff_option",
    "ونيمبورت_كوماندس_خيارات_أضف_ساورسيس_خيار": "unimport.commands.options.add_sources_option",
    "ونيمبورت_كوماندس_خيارات_أضف_فورمات_خيار": "unimport.commands.options.add_format_option",
    "ونيمبورت_كوماندس_خيارات_أضف_فيرسيون_خيار": "unimport.commands.options.add_version_option",
    "ونيمبورت_كوماندس_خيارات_أضف_كولور_خيار": "unimport.commands.options.add_color_option",
    "ونيمبورت_كوماندس_خيارات_أضف_يجنور_ينيت_خيار": "unimport.commands.options.add_ignore_init_option",
    "ونيمبورت_ميتا_ماك_سينجليتون_ويث_بارامس": "unimport.meta.MakeSingletonWithParams",
    "ونيمبورت_مين_مين": "unimport.main.Main",
    "ونيمبورت_مين_مين_احذف": "unimport.main.Main.remove",
    "ونيمبورت_مين_مين_ارجف_إلى_إعداد": "unimport.main.Main.argv_to_config",
    "ونيمبورت_مين_مين_بيرميسيون": "unimport.main.Main.permission",
    "ونيمبورت_مين_مين_تشيك": "unimport.main.Main.check",
    "ونيمبورت_مين_مين_جلب_ريسولتس": "unimport.main.Main.get_results",
    "ونيمبورت_مين_مين_ديف": "unimport.main.Main.diff",
    "ونيمبورت_مين_مين_ريبورت_خطأ": "unimport.main.Main.report_error",
    "ونيمبورت_مين_مين_شغّل": "unimport.main.Main.run",
    "ونيمبورت_مين_مين_يكسيت_كود": "unimport.main.Main.exit_code",
    "ونيمبورت_وتيلس_اقرأ": "unimport.utils.read",
    "ونيمبورت_وتيلس_جلب_استثناء_قائمة_فروم_جيتيجنور": "unimport.utils.get_exclude_list_from_gitignore",
    "ونيمبورت_وتيلس_ديف": "unimport.utils.diff",
    "ونيمبورت_وتيلس_قائمة_باثس": "unimport.utils.list_paths",
    "ونيمبورت_يكسيبتيونس_إعداد_ملف_نوت_فاوند": "unimport.exceptions.ConfigFileNotFound",
    "ونيمبورت_يكسيبتيونس_ونسوبورتيد_إعداد_ملف": "unimport.exceptions.UnsupportedConfigFile",
    "ونيمبورت_يكسيبتيونس_ونكنون_إعداد_مفتاح_استثناء": "unimport.exceptions.UnknownConfigKeyException",
    "ونيمبورت_يكسيبتيونس_ونيمبورت_أساس_استثناء": "unimport.exceptions.UnimportBaseException",
    "ونيمبورت_ينومس_كولور": "unimport.enums.Color",
    "ونيمبورت_ينومس_كولور_سيليكت": "unimport.enums.ColorSelect",
    "ونيمبورت_ينومس_يموجي": "unimport.enums.Emoji",
}

UNIMPORT_CONSTS = {
    "ونيمبورت_إعداد_تيرمينال_سوبورت_COLOR": "unimport.config.TERMINAL_SUPPORT_COLOR",
    "ونيمبورت_اناليزيرس_ديكاراتورس_ونوسيد_يمبورت_NOQA_CODE": "unimport.analyzers.decarators.UNUSED_IMPORT_NOQA_CODE",
    "ونيمبورت_كولور_تيرمينال_سوبورت_COLOR": "unimport.color.TERMINAL_SUPPORT_COLOR",
    "ونيمبورت_كونستانتس_GLOB_باتيرن": "unimport.constants.GLOB_PATTERN",
    "ونيمبورت_كونستانتس_INIT_FILE_يجنور_REGEX": "unimport.constants.INIT_FILE_IGNORE_REGEX",
    "ونيمبورت_كونستانتس_PY310_PLUS": "unimport.constants.PY310_PLUS",
    "ونيمبورت_كونستانتس_PY311_PLUS": "unimport.constants.PY311_PLUS",
    "ونيمبورت_كونستانتس_PY312_PLUS": "unimport.constants.PY312_PLUS",
    "ونيمبورت_كونستانتس_PY313_PLUS": "unimport.constants.PY313_PLUS",
    "ونيمبورت_كونستانتس_PY314_PLUS": "unimport.constants.PY314_PLUS",
    "ونيمبورت_كونستانتس_PY39_PLUS": "unimport.constants.PY39_PLUS",
    "ونيمبورت_كونستانتس_استثناء_REGEX_باتيرن": "unimport.constants.EXCLUDE_REGEX_PATTERN",
    "ونيمبورت_كونستانتس_اوتبوت_فورمات_JSON": "unimport.constants.OUTPUT_FORMAT_JSON",
    "ونيمبورت_كونستانتس_اوتبوت_فورمات_TEXT": "unimport.constants.OUTPUT_FORMAT_TEXT",
    "ونيمبورت_كونستانتس_تضمين_REGEX_باتيرن": "unimport.constants.INCLUDE_REGEX_PATTERN",
    "ونيمبورت_كونستانتس_ستدليب_PATH": "unimport.constants.STDLIB_PATH",
    "ونيمبورت_ينومس_كولور_BLACK": "unimport.enums.Color.BLACK",
    "ونيمبورت_ينومس_كولور_BLUE": "unimport.enums.Color.BLUE",
    "ونيمبورت_ينومس_كولور_BOLD_WHITE": "unimport.enums.Color.BOLD_WHITE",
    "ونيمبورت_ينومس_كولور_CYAN": "unimport.enums.Color.CYAN",
    "ونيمبورت_ينومس_كولور_GREEN": "unimport.enums.Color.GREEN",
    "ونيمبورت_ينومس_كولور_RED": "unimport.enums.Color.RED",
    "ونيمبورت_ينومس_كولور_RESET": "unimport.enums.Color.RESET",
    "ونيمبورت_ينومس_كولور_WHITE": "unimport.enums.Color.WHITE",
    "ونيمبورت_ينومس_كولور_سيليكت_AUTO": "unimport.enums.ColorSelect.AUTO",
    "ونيمبورت_ينومس_كولور_سيليكت_NEVER": "unimport.enums.ColorSelect.NEVER",
    "ونيمبورت_ينومس_كولور_سيليكت_دائماً": "unimport.enums.ColorSelect.ALWAYS",
    "ونيمبورت_ينومس_كولور_ماجينتا": "unimport.enums.Color.MAGENTA",
    "ونيمبورت_ينومس_كولور_يلو": "unimport.enums.Color.YELLOW",
    "ونيمبورت_ينومس_يموجي_STAR": "unimport.enums.Emoji.STAR",
    "ونيمبورت_ينومس_يموجي_بارتينج_FACE": "unimport.enums.Emoji.PARTYING_FACE",
}

IMPORT_MODULES = ['unimport', 'unimport.analyzers.decarators', 'unimport.analyzers.import_statement', 'unimport.analyzers.importable', 'unimport.analyzers.main', 'unimport.analyzers.name', 'unimport.analyzers.utils', 'unimport.color', 'unimport.commands.check', 'unimport.commands.diff', 'unimport.commands.options', 'unimport.commands.parser', 'unimport.commands.permission', 'unimport.commands.remove', 'unimport.config', 'unimport.constants', 'unimport.enums', 'unimport.exceptions', 'unimport.main', 'unimport.meta', 'unimport.refactor', 'unimport.statement', 'unimport.utils']
IMPORT_CHECK = r"(?<![\w.])(?:unimport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNIMPORT_HELP = [
    "# unimport - مكتبة unimport للغة APL",
]

_UNIMPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unimport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNIMPORT_CONSTS:
        return UNIMPORT_CONSTS[word]
    if word in UNIMPORT_FUNCS:
        return UNIMPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNIMPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNIMPORT_TOKEN.sub(_unimport_replace, text)
