# مكتبة unimport للغة APL

مكتبة unimport للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unimport`.

## التثبيت

```
عمار مكتبة تحميل unimport
```

أو من داخل مشروعك:

```apl
استورد unimport
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unimport`، فلازم تكون متسطبة:

```
pip install unimport
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 140، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيمبورت_إعداد_إعداد` | `unimport.config.Config` | دالة |
| `ونيمبورت_إعداد_إعداد_بويلد` | `unimport.config.Config.build` | دالة |
| `ونيمبورت_إعداد_إعداد_جلب_باثس` | `unimport.config.Config.get_paths` | دالة |
| `ونيمبورت_إعداد_إعداد_جلب_جوبس` | `unimport.config.Config.get_jobs` | دالة |
| `ونيمبورت_إعداد_إعداد_جلب_كولور_تشويسيس` | `unimport.config.Config.get_color_choices` | دالة |
| `ونيمبورت_إعداد_إعداد_نورماليز_بير_ملف_يجنوريس` | `unimport.config.Config.normalize_per_file_ignores` | دالة |
| `ونيمبورت_إعداد_إعداد_هل_وس_كولور` | `unimport.config.Config.is_use_color` | دالة |
| `ونيمبورت_إعداد_إعداد_هل_يجنوريد_يمبورت` | `unimport.config.Config.is_ignored_import` | دالة |
| `ونيمبورت_إعداد_بارس_إعداد` | `unimport.config.ParseConfig` | دالة |
| `ونيمبورت_إعداد_بارس_إعداد_بارس` | `unimport.config.ParseConfig.parse` | دالة |
| `ونيمبورت_إعداد_بارس_إعداد_بارس_ارجس` | `unimport.config.ParseConfig.parse_args` | دالة |
| `ونيمبورت_إعداد_بارس_إعداد_بارس_تومل` | `unimport.config.ParseConfig.parse_toml` | دالة |
| `ونيمبورت_إعداد_بارس_إعداد_بارس_كفج` | `unimport.config.ParseConfig.parse_cfg` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير` | `unimport.analyzers.name.NameAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_اربط_فيسيت` | `unimport.analyzers.name.NameAnalyzer.join_visit` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_ترافيرس` | `unimport.analyzers.name.NameAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اتريبوت` | `unimport.analyzers.name.NameAnalyzer.visit_Attribute` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_ارج` | `unimport.analyzers.name.NameAnalyzer.visit_arg` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_استدعاء` | `unimport.analyzers.name.NameAnalyzer.visit_Call` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسم` | `unimport.analyzers.name.NameAnalyzer.visit_Name` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسيجن` | `unimport.analyzers.name.NameAnalyzer.visit_Assign` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `unimport.analyzers.name.NameAnalyzer.visit_AsyncFunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_سوبسكريبت` | `unimport.analyzers.name.NameAnalyzer.visit_Subscript` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_فونكتيون_ديف` | `unimport.analyzers.name.NameAnalyzer.visit_FunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_كلاس_ديف` | `unimport.analyzers.name.NameAnalyzer.visit_ClassDef` | دالة |
| `ونيمبورت_اناليزيرس_اسم_اسم_اناليزير_فيسيت_كونستانت` | `unimport.analyzers.name.NameAnalyzer.visit_Constant` | دالة |
| `ونيمبورت_اناليزيرس_ديكاراتورس_جينيريك_فيسيت` | `unimport.analyzers.decarators.generic_visit` | دالة |
| `ونيمبورت_اناليزيرس_ديكاراتورس_سكيب_يمبورت` | `unimport.analyzers.decarators.skip_import` | دالة |
| `ونيمبورت_اناليزيرس_ديكاراتورس_هل_سكيب_كومينت` | `unimport.analyzers.decarators.is_skip_comment` | دالة |
| `ونيمبورت_اناليزيرس_مين_مين_اناليزير` | `unimport.analyzers.main.MainAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_مين_مين_اناليزير_امسح` | `unimport.analyzers.main.MainAnalyzer.clear` | دالة |
| `ونيمبورت_اناليزيرس_مين_مين_اناليزير_ترافيرس` | `unimport.analyzers.main.MainAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_مين_مين_اناليزير_سكيب_ملف` | `unimport.analyzers.main.MainAnalyzer.skip_file` | دالة |
| `ونيمبورت_اناليزيرس_وتيلس_أول_بارينت_طابق` | `unimport.analyzers.utils.first_parent_match` | دالة |
| `ونيمبورت_اناليزيرس_وتيلس_جلب_بارينتس` | `unimport.analyzers.utils.get_parents` | دالة |
| `ونيمبورت_اناليزيرس_وتيلس_جلب_ديفينيد_ناميس` | `unimport.analyzers.utils.get_defined_names` | دالة |
| `ونيمبورت_اناليزيرس_وتيلس_ضبط_تري_بارينتس` | `unimport.analyzers.utils.set_tree_parents` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير` | `unimport.analyzers.import_statement.ImportAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_ترافيرس` | `unimport.analyzers.import_statement.ImportAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_جلب_سوجيستيونس` | `unimport.analyzers.import_statement.ImportAnalyzer.get_suggestions` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_AsyncFunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_تري` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_Try` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_تري_ستار` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_TryStar` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_ديف` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_def` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_فونكتيون_ديف` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_FunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_كلاس_ديف` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_ClassDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يف` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_If` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يمبورت` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_Import` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_فيسيت_يمبورت_فروم` | `unimport.analyzers.import_statement.ImportAnalyzer.visit_ImportFrom` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_هل_يف_ديسباتش` | `unimport.analyzers.import_statement.ImportAnalyzer.is_if_dispatch` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_هل_يكسبليسيت_ريكسبورت` | `unimport.analyzers.import_statement.ImportAnalyzer.is_explicit_reexport` | دالة |
| `ونيمبورت_اناليزيرس_يمبورت_ستاتيمينت_يمبورت_اناليزير_يجيت_يمبورتابل_اسم` | `unimport.analyzers.import_statement.ImportAnalyzer.iget_importable_name` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير` | `unimport.analyzers.importable.SuggestionNameAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_ترافيرس` | `unimport.analyzers.importable.SuggestionNameAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_اسيجن` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_Assign` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_AsyncFunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_ديف` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_def` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_فونكتيون_ديف` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_FunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_كلاس_ديف` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_ClassDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_يمبورت` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_Import` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_سوجيستيون_اسم_اناليزير_فيسيت_يمبورت_فروم` | `unimport.analyzers.importable.SuggestionNameAnalyzer.visit_ImportFrom` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير` | `unimport.analyzers.importable.ImportableNameAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_ترافيرس` | `unimport.analyzers.importable.ImportableNameAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_اسيجن` | `unimport.analyzers.importable.ImportableNameAnalyzer.visit_Assign` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_ان_اسيجن` | `unimport.analyzers.importable.ImportableNameAnalyzer.visit_AnnAssign` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_اوج_اسيجن` | `unimport.analyzers.importable.ImportableNameAnalyzer.visit_AugAssign` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_اناليزير_فيسيت_يكسبر` | `unimport.analyzers.importable.ImportableNameAnalyzer.visit_Expr` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_ترافيرس` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.traverse` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_اسينك_فونكتيون_ديف` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_AsyncFunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_ديف` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_def` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_فونكتيون_ديف` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_FunctionDef` | دالة |
| `ونيمبورت_اناليزيرس_يمبورتابل_يمبورتابل_اسم_ويث_سكوب_اناليزير_فيسيت_كلاس_ديف` | `unimport.analyzers.importable.ImportableNameWithScopeAnalyzer.visit_ClassDef` | دالة |
| `ونيمبورت_ريفاكتور_ريفاكتور_نص` | `unimport.refactor.refactor_string` | دالة |
| `ونيمبورت_ستاتيمينت_اسم` | `unimport.statement.Name` | دالة |
| `ونيمبورت_ستاتيمينت_اسم_امسح` | `unimport.statement.Name.clear` | دالة |
| `ونيمبورت_ستاتيمينت_اسم_ريجيستير` | `unimport.statement.Name.register` | دالة |
| `ونيمبورت_ستاتيمينت_اسم_طابق` | `unimport.statement.Name.match` | دالة |
| `ونيمبورت_ستاتيمينت_اسم_طابق_2` | `unimport.statement.Name.match_2` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب` | `unimport.statement.Scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_أضف_جلوبال_سكوب` | `unimport.statement.Scope.add_global_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_أضف_كورينت_سكوب` | `unimport.statement.Scope.add_current_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_احذف_كورينت_سكوب` | `unimport.statement.Scope.remove_current_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_امسح` | `unimport.statement.Scope.clear` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_جلب_بريفياوس_سكوب` | `unimport.statement.Scope.get_previous_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_جلب_جلوبال_سكوب` | `unimport.statement.Scope.get_global_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_جلب_سكوب_حسب_كورينت_نود` | `unimport.statement.Scope.get_scope_by_current_node` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_جلب_كورينت_سكوب` | `unimport.statement.Scope.get_current_scope` | دالة |
| `ونيمبورت_ستاتيمينت_سكوب_ريجيستير` | `unimport.statement.Scope.register` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت` | `unimport.statement.Import` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_امسح` | `unimport.statement.Import.clear` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_جلب_ونوسيد_يمبورتس` | `unimport.statement.Import.get_unused_imports` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_ريجيستير` | `unimport.statement.Import.register` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_طابق_نيريست_دوبليكات_يمبورت` | `unimport.statement.Import.match_nearest_duplicate_import` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_فروم` | `unimport.statement.ImportFrom` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_فروم_ريجيستير` | `unimport.statement.ImportFrom.register` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_فروم_هل_طابق_سوب_باكاجيس` | `unimport.statement.ImportFrom.is_match_sub_packages` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_هل_طابق_سوب_باكاجيس` | `unimport.statement.Import.is_match_sub_packages` | دالة |
| `ونيمبورت_ستاتيمينت_يمبورت_هل_وسيد` | `unimport.statement.Import.is_used` | دالة |
| `ونيمبورت_كولور_بينت` | `unimport.color.paint` | دالة |
| `ونيمبورت_كولور_فرق` | `unimport.color.difference` | دالة |
| `ونيمبورت_كوماندس_بارسير_جينيرات_بارسير` | `unimport.commands.parser.generate_parser` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_إعداد_خيار` | `unimport.commands.options.add_config_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_احذف_خيار` | `unimport.commands.options.add_remove_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_استثناء_خيار` | `unimport.commands.options.add_exclude_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_بيرميسيون_خيار` | `unimport.commands.options.add_permission_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_تشيك_خيار` | `unimport.commands.options.add_check_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_تضمين_خيار` | `unimport.commands.options.add_include_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_تضمين_ستار_يمبورت_خيار` | `unimport.commands.options.add_include_star_import_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_جوبس_خيار` | `unimport.commands.options.add_jobs_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_جيتيجنور_خيار` | `unimport.commands.options.add_gitignore_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_ديسابل_اوتو_ديسكوفيري_إعداد_خيار` | `unimport.commands.options.add_disable_auto_discovery_config_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_ديف_خيار` | `unimport.commands.options.add_diff_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_ساورسيس_خيار` | `unimport.commands.options.add_sources_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_فورمات_خيار` | `unimport.commands.options.add_format_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_فيرسيون_خيار` | `unimport.commands.options.add_version_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_كولور_خيار` | `unimport.commands.options.add_color_option` | دالة |
| `ونيمبورت_كوماندس_خيارات_أضف_يجنور_ينيت_خيار` | `unimport.commands.options.add_ignore_init_option` | دالة |
| `ونيمبورت_ميتا_ماك_سينجليتون_ويث_بارامس` | `unimport.meta.MakeSingletonWithParams` | دالة |
| `ونيمبورت_مين_مين` | `unimport.main.Main` | دالة |
| `ونيمبورت_مين_مين_احذف` | `unimport.main.Main.remove` | دالة |
| `ونيمبورت_مين_مين_ارجف_إلى_إعداد` | `unimport.main.Main.argv_to_config` | دالة |
| `ونيمبورت_مين_مين_بيرميسيون` | `unimport.main.Main.permission` | دالة |
| `ونيمبورت_مين_مين_تشيك` | `unimport.main.Main.check` | دالة |
| `ونيمبورت_مين_مين_جلب_ريسولتس` | `unimport.main.Main.get_results` | دالة |
| `ونيمبورت_مين_مين_ديف` | `unimport.main.Main.diff` | دالة |
| `ونيمبورت_مين_مين_ريبورت_خطأ` | `unimport.main.Main.report_error` | دالة |
| `ونيمبورت_مين_مين_شغّل` | `unimport.main.Main.run` | دالة |
| `ونيمبورت_مين_مين_يكسيت_كود` | `unimport.main.Main.exit_code` | دالة |
| `ونيمبورت_وتيلس_اقرأ` | `unimport.utils.read` | دالة |
| `ونيمبورت_وتيلس_جلب_استثناء_قائمة_فروم_جيتيجنور` | `unimport.utils.get_exclude_list_from_gitignore` | دالة |
| `ونيمبورت_وتيلس_ديف` | `unimport.utils.diff` | دالة |
| `ونيمبورت_وتيلس_قائمة_باثس` | `unimport.utils.list_paths` | دالة |
| `ونيمبورت_يكسيبتيونس_إعداد_ملف_نوت_فاوند` | `unimport.exceptions.ConfigFileNotFound` | دالة |
| `ونيمبورت_يكسيبتيونس_ونسوبورتيد_إعداد_ملف` | `unimport.exceptions.UnsupportedConfigFile` | دالة |
| `ونيمبورت_يكسيبتيونس_ونكنون_إعداد_مفتاح_استثناء` | `unimport.exceptions.UnknownConfigKeyException` | دالة |
| `ونيمبورت_يكسيبتيونس_ونيمبورت_أساس_استثناء` | `unimport.exceptions.UnimportBaseException` | دالة |
| `ونيمبورت_ينومس_كولور` | `unimport.enums.Color` | دالة |
| `ونيمبورت_ينومس_كولور_سيليكت` | `unimport.enums.ColorSelect` | دالة |
| `ونيمبورت_ينومس_يموجي` | `unimport.enums.Emoji` | دالة |
| `ونيمبورت_إعداد_تيرمينال_سوبورت_COLOR` | `unimport.config.TERMINAL_SUPPORT_COLOR` | ثابت |
| `ونيمبورت_اناليزيرس_ديكاراتورس_ونوسيد_يمبورت_NOQA_CODE` | `unimport.analyzers.decarators.UNUSED_IMPORT_NOQA_CODE` | ثابت |
| `ونيمبورت_كولور_تيرمينال_سوبورت_COLOR` | `unimport.color.TERMINAL_SUPPORT_COLOR` | ثابت |
| `ونيمبورت_كونستانتس_GLOB_باتيرن` | `unimport.constants.GLOB_PATTERN` | ثابت |
| `ونيمبورت_كونستانتس_INIT_FILE_يجنور_REGEX` | `unimport.constants.INIT_FILE_IGNORE_REGEX` | ثابت |
| `ونيمبورت_كونستانتس_PY310_PLUS` | `unimport.constants.PY310_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_PY311_PLUS` | `unimport.constants.PY311_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_PY312_PLUS` | `unimport.constants.PY312_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_PY313_PLUS` | `unimport.constants.PY313_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_PY314_PLUS` | `unimport.constants.PY314_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_PY39_PLUS` | `unimport.constants.PY39_PLUS` | ثابت |
| `ونيمبورت_كونستانتس_استثناء_REGEX_باتيرن` | `unimport.constants.EXCLUDE_REGEX_PATTERN` | ثابت |
| `ونيمبورت_كونستانتس_اوتبوت_فورمات_JSON` | `unimport.constants.OUTPUT_FORMAT_JSON` | ثابت |
| `ونيمبورت_كونستانتس_اوتبوت_فورمات_TEXT` | `unimport.constants.OUTPUT_FORMAT_TEXT` | ثابت |
| `ونيمبورت_كونستانتس_تضمين_REGEX_باتيرن` | `unimport.constants.INCLUDE_REGEX_PATTERN` | ثابت |
| `ونيمبورت_كونستانتس_ستدليب_PATH` | `unimport.constants.STDLIB_PATH` | ثابت |
| `ونيمبورت_ينومس_كولور_BLACK` | `unimport.enums.Color.BLACK` | ثابت |
| `ونيمبورت_ينومس_كولور_BLUE` | `unimport.enums.Color.BLUE` | ثابت |
| `ونيمبورت_ينومس_كولور_BOLD_WHITE` | `unimport.enums.Color.BOLD_WHITE` | ثابت |
| `ونيمبورت_ينومس_كولور_CYAN` | `unimport.enums.Color.CYAN` | ثابت |
| `ونيمبورت_ينومس_كولور_GREEN` | `unimport.enums.Color.GREEN` | ثابت |
| `ونيمبورت_ينومس_كولور_RED` | `unimport.enums.Color.RED` | ثابت |
| `ونيمبورت_ينومس_كولور_RESET` | `unimport.enums.Color.RESET` | ثابت |
| `ونيمبورت_ينومس_كولور_WHITE` | `unimport.enums.Color.WHITE` | ثابت |
| `ونيمبورت_ينومس_كولور_سيليكت_AUTO` | `unimport.enums.ColorSelect.AUTO` | ثابت |
| `ونيمبورت_ينومس_كولور_سيليكت_NEVER` | `unimport.enums.ColorSelect.NEVER` | ثابت |
| `ونيمبورت_ينومس_كولور_سيليكت_دائماً` | `unimport.enums.ColorSelect.ALWAYS` | ثابت |
| `ونيمبورت_ينومس_كولور_ماجينتا` | `unimport.enums.Color.MAGENTA` | ثابت |
| `ونيمبورت_ينومس_كولور_يلو` | `unimport.enums.Color.YELLOW` | ثابت |
| `ونيمبورت_ينومس_يموجي_STAR` | `unimport.enums.Emoji.STAR` | ثابت |
| `ونيمبورت_ينومس_يموجي_بارتينج_FACE` | `unimport.enums.Emoji.PARTYING_FACE` | ثابت |
