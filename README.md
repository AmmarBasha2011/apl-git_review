Last updated: 2026-12-15

# مكتبة git_review للغة APL

مكتبة git_review للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `git_review`.

## التثبيت

```
عمار مكتبة تحميل git_review
```

أو من داخل مشروعك:

```apl
استورد git_review
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `git_review`، فلازم تكون متسطبة:

```
pip install git-review
```

## الكلمات اللي بتضيفها

**118 عنصراً عربياً** (الدوال: 85، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيت_ريفيو_كمد_أضف_ريموت` | `git_review.cmd.add_remote` | دالة |
| `جيت_ريفيو_كمد_إعداد` | `git_review.cmd.Config` | دالة |
| `جيت_ريفيو_كمد_ابورت_ريباس` | `git_review.cmd.abort_rebase` | دالة |
| `جيت_ريفيو_كمد_احذف_برانتش_فيليد` | `git_review.cmd.DeleteBranchFailed` | دالة |
| `جيت_ريفيو_كمد_اسيرت_فاليد_ريفيويرس` | `git_review.cmd.assert_valid_reviewers` | دالة |
| `جيت_ريفيو_كمد_اسيرت_فاليد_هاشتاجس` | `git_review.cmd.assert_valid_hashtags` | دالة |
| `جيت_ريفيو_كمد_اسيرت_فاليد_وهيتيسباك` | `git_review.cmd.assert_valid_whitespace` | دالة |
| `جيت_ريفيو_كمد_اسيرت_واحد_تشانج` | `git_review.cmd.assert_one_change` | دالة |
| `جيت_ريفيو_كمد_الياس_ورل` | `git_review.cmd.alias_url` | دالة |
| `جيت_ريفيو_كمد_باتش_ضبط_جيت_تشيريبيك_فيليد` | `git_review.cmd.PatchSetGitCherrypickFailed` | دالة |
| `جيت_ريفيو_كمد_باتش_ضبط_جيت_فيتش_فيليد` | `git_review.cmd.PatchSetGitFetchFailed` | دالة |
| `جيت_ريفيو_كمد_باتش_ضبط_نوت_فاوند` | `git_review.cmd.PatchSetNotFound` | دالة |
| `جيت_ريفيو_كمد_بارس_تراكينج` | `git_review.cmd.parse_tracking` | دالة |
| `جيت_ريفيو_كمد_بارس_جيريت_سش_بارامس_فروم_جيت_ورل` | `git_review.cmd.parse_gerrit_ssh_params_from_git_url` | دالة |
| `جيت_ريفيو_كمد_بارس_ريفيو_رقم` | `git_review.cmd.parse_review_number` | دالة |
| `جيت_ريفيو_كمد_برانتش_تراكينج_ميسماتش` | `git_review.cmd.BranchTrackingMismatch` | دالة |
| `جيت_ريفيو_كمد_برينتوراب` | `git_review.cmd.printwrap` | دالة |
| `جيت_ريفيو_كمد_بوبولات_ريوريتيس` | `git_review.cmd.populate_rewrites` | دالة |
| `جيت_ريفيو_كمد_بويلد_ريفيو_رقم` | `git_review.cmd.build_review_number` | دالة |
| `جيت_ريفيو_كمد_تشانج_ضبط_استثناء` | `git_review.cmd.ChangeSetException` | دالة |
| `جيت_ريفيو_كمد_تشيريبيك_ريفيو` | `git_review.cmd.cherrypick_review` | دالة |
| `جيت_ريفيو_كمد_تشيك_ريموت` | `git_review.cmd.check_remote` | دالة |
| `جيت_ريفيو_كمد_تشيك_كولور_سوبورت` | `git_review.cmd.check_color_support` | دالة |
| `جيت_ريفيو_كمد_تشيك_وس_كولور_اوتبوت` | `git_review.cmd.check_use_color_output` | دالة |
| `جيت_ريفيو_كمد_تشيكاوت_باك_يكسيستينج_برانتش_فيليد` | `git_review.cmd.CheckoutBackExistingBranchFailed` | دالة |
| `جيت_ريفيو_كمد_تشيكاوت_جديد_برانتش_فيليد` | `git_review.cmd.CheckoutNewBranchFailed` | دالة |
| `جيت_ريفيو_كمد_تشيكاوت_ريفيو` | `git_review.cmd.checkout_review` | دالة |
| `جيت_ريفيو_كمد_تشيكاوت_يكسيستينج_برانتش_فيليد` | `git_review.cmd.CheckoutExistingBranchFailed` | دالة |
| `جيت_ريفيو_كمد_تيست_ريموت_ورل` | `git_review.cmd.test_remote_url` | دالة |
| `جيت_ريفيو_كمد_جلب_برانتش_اسم` | `git_review.cmd.get_branch_name` | دالة |
| `جيت_ريفيو_كمد_جلب_جيت_فيرسيون` | `git_review.cmd.get_git_version` | دالة |
| `جيت_ريفيو_كمد_جلب_ريموت_ورل` | `git_review.cmd.get_remote_url` | دالة |
| `جيت_ريفيو_كمد_جلب_فيرسيون` | `git_review.cmd.get_version` | دالة |
| `جيت_ريفيو_كمد_جيت_إعداد_استثناء` | `git_review.cmd.GitConfigException` | دالة |
| `جيت_ريفيو_كمد_جيت_إعداد_جلب_قيمة` | `git_review.cmd.git_config_get_value` | دالة |
| `جيت_ريفيو_كمد_جيت_جلب_هوكس_مسار` | `git_review.cmd.git_get_hooks_path` | دالة |
| `جيت_ريفيو_كمد_جيت_ديريكتوريس` | `git_review.cmd.git_directories` | دالة |
| `جيت_ريفيو_كمد_جيت_ديريكتوريس_استثناء` | `git_review.cmd.GitDirectoriesException` | دالة |
| `جيت_ريفيو_كمد_جيت_ريفيو_استثناء` | `git_review.cmd.GitReviewException` | دالة |
| `جيت_ريفيو_كمد_جيت_كريدينتيالس` | `git_review.cmd.git_credentials` | دالة |
| `جيت_ريفيو_كمد_جيريت_كونيكتيون_استثناء` | `git_review.cmd.GerritConnectionException` | دالة |
| `جيت_ريفيو_كمد_حدّث_ريموت` | `git_review.cmd.update_remote` | دالة |
| `جيت_ريفيو_كمد_حمّل_إعداد_ملف` | `git_review.cmd.load_config_file` | دالة |
| `جيت_ريفيو_كمد_ريباس_تشانجيس` | `git_review.cmd.rebase_changes` | دالة |
| `جيت_ريفيو_كمد_ريسولف_تراكينج` | `git_review.cmd.resolve_tracking` | دالة |
| `جيت_ريفيو_كمد_ريسيت_كيب_فيليد` | `git_review.cmd.ResetKeepFailed` | دالة |
| `جيت_ريفيو_كمد_ريفيو` | `git_review.cmd.Review` | دالة |
| `جيت_ريفيو_كمد_ريفيو_نوت_فاوند` | `git_review.cmd.ReviewNotFound` | دالة |
| `جيت_ريفيو_كمد_ريفيو_ينفورماتيون_نوت_فاوند` | `git_review.cmd.ReviewInformationNotFound` | دالة |
| `جيت_ريفيو_كمد_ريفيوس_برينتير` | `git_review.cmd.ReviewsPrinter` | دالة |
| `جيت_ريفيو_كمد_ريفيوس_برينتير_أضف_ريفيو` | `git_review.cmd.ReviewsPrinter.add_review` | دالة |
| `جيت_ريفيو_كمد_ريفيوس_برينتير_برينت_ريفيو` | `git_review.cmd.ReviewsPrinter.print_review` | دالة |
| `جيت_ريفيو_كمد_ريفيوس_برينتير_دو_برينت` | `git_review.cmd.ReviewsPrinter.do_print` | دالة |
| `جيت_ريفيو_كمد_سيمبوليك_ريف_فيليد` | `git_review.cmd.SymbolicRefFailed` | دالة |
| `جيت_ريفيو_كمد_شغّل_كوستوم_سكريبت` | `git_review.cmd.run_custom_script` | دالة |
| `جيت_ريفيو_كمد_شغّل_كوماند` | `git_review.cmd.run_command` | دالة |
| `جيت_ريفيو_كمد_شغّل_كوماند_ستاتوس` | `git_review.cmd.run_command_status` | دالة |
| `جيت_ريفيو_كمد_شغّل_كوماند_يكسك` | `git_review.cmd.run_command_exc` | دالة |
| `جيت_ريفيو_كمد_شغّل_هتب_يكسك` | `git_review.cmd.run_http_exc` | دالة |
| `جيت_ريفيو_كمد_ضبط_كولور_اوتبوت` | `git_review.cmd.set_color_output` | دالة |
| `جيت_ريفيو_كمد_ضبط_هوكس_كوميت_مسج` | `git_review.cmd.set_hooks_commit_msg` | دالة |
| `جيت_ريفيو_كمد_ضبط_وبستريم_برانتش_فيليد` | `git_review.cmd.SetUpstreamBranchFailed` | دالة |
| `جيت_ريفيو_كمد_فور_يتش_ريف_فيليد` | `git_review.cmd.ForEachRefFailed` | دالة |
| `جيت_ريفيو_كمد_فيتش_ريفيو` | `git_review.cmd.fetch_review` | دالة |
| `جيت_ريفيو_كمد_فينيش_برانتش` | `git_review.cmd.finish_branch` | دالة |
| `جيت_ريفيو_كمد_قائمة_ريفيوس` | `git_review.cmd.list_reviews` | دالة |
| `جيت_ريفيو_كمد_كانوت_بارس_افتح_تشانجيسيتس` | `git_review.cmd.CannotParseOpenChangesets` | دالة |
| `جيت_ريفيو_كمد_كانوت_كويري_افتح_تشانجيسيتس` | `git_review.cmd.CannotQueryOpenChangesets` | دالة |
| `جيت_ريفيو_كمد_كانوت_كويري_باتش_ضبط` | `git_review.cmd.CannotQueryPatchSet` | دالة |
| `جيت_ريفيو_كمد_كانوت_ينستال_هوك` | `git_review.cmd.CannotInstallHook` | دالة |
| `جيت_ريفيو_كمد_كوستوم_سكريبت_استثناء` | `git_review.cmd.CustomScriptException` | دالة |
| `جيت_ريفيو_كمد_كولورس` | `git_review.cmd.colors` | دالة |
| `جيت_ريفيو_كمد_كوماند_فيليد` | `git_review.cmd.CommandFailed` | دالة |
| `جيت_ريفيو_كمد_كومبار_ريفيو` | `git_review.cmd.compare_review` | دالة |
| `جيت_ريفيو_كمد_كونفيرت_منطقي` | `git_review.cmd.convert_bool` | دالة |
| `جيت_ريفيو_كمد_كويري_ريفيوس` | `git_review.cmd.query_reviews` | دالة |
| `جيت_ريفيو_كمد_كويري_ريفيوس_وفير_سش` | `git_review.cmd.query_reviews_over_ssh` | دالة |
| `جيت_ريفيو_كمد_كويري_ريفيوس_وفير_هتب` | `git_review.cmd.query_reviews_over_http` | دالة |
| `جيت_ريفيو_كمد_ماك_ريموت_ورل` | `git_review.cmd.make_remote_url` | دالة |
| `جيت_ريفيو_كمد_مالفورميد_ينبوت` | `git_review.cmd.MalformedInput` | دالة |
| `جيت_ريفيو_كمد_مين` | `git_review.cmd.main` | دالة |
| `جيت_ريفيو_كمد_هتب_كود_2_ريتورن_كود` | `git_review.cmd.http_code_2_return_code` | دالة |
| `جيت_ريفيو_كمد_وارن` | `git_review.cmd.warn` | دالة |
| `جيت_ريفيو_كمد_وندو_ريباس` | `git_review.cmd.undo_rebase` | دالة |
| `جيت_ريفيو_كمد_ينفاليد_باتشسيتس_إلى_كومبار` | `git_review.cmd.InvalidPatchsetsToCompare` | دالة |
| `جيت_ريفيو_كمد_LOCAL_MODE` | `git_review.cmd.LOCAL_MODE` | ثابت |
| `جيت_ريفيو_كمد_USER_إعداد` | `git_review.cmd.USER_CONFIG` | ثابت |
| `جيت_ريفيو_كمد_احذف_برانتش_فيليد_EXIT_CODE` | `git_review.cmd.DeleteBranchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_باتش_ضبط_جيت_تشيريبيك_فيليد_EXIT_CODE` | `git_review.cmd.PatchSetGitCherrypickFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_باتش_ضبط_جيت_فيتش_فيليد_EXIT_CODE` | `git_review.cmd.PatchSetGitFetchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_باتش_ضبط_نوت_فاوند_EXIT_CODE` | `git_review.cmd.PatchSetNotFound.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_برانتش_تراكينج_ميسماتش_EXIT_CODE` | `git_review.cmd.BranchTrackingMismatch.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_تشيكاوت_باك_يكسيستينج_برانتش_فيليد_EXIT_CODE` | `git_review.cmd.CheckoutBackExistingBranchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_تشيكاوت_جديد_برانتش_فيليد_EXIT_CODE` | `git_review.cmd.CheckoutNewBranchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_تشيكاوت_يكسيستينج_برانتش_فيليد_EXIT_CODE` | `git_review.cmd.CheckoutExistingBranchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_جلوبال_إعداد` | `git_review.cmd.GLOBAL_CONFIG` | ثابت |
| `جيت_ريفيو_كمد_جيت_إعداد_استثناء_EXIT_CODE` | `git_review.cmd.GitConfigException.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_جيت_ديريكتوريس_استثناء_EXIT_CODE` | `git_review.cmd.GitDirectoriesException.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_جيت_ريفيو_استثناء_EXIT_CODE` | `git_review.cmd.GitReviewException.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_جيريت_كونيكتيون_استثناء_EXIT_CODE` | `git_review.cmd.GerritConnectionException.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_حدّث` | `git_review.cmd.UPDATE` | ثابت |
| `جيت_ريفيو_كمد_ريسيت_كيب_فيليد_EXIT_CODE` | `git_review.cmd.ResetKeepFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_ريفيو_نوت_فاوند_EXIT_CODE` | `git_review.cmd.ReviewNotFound.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_ريفيو_ينفورماتيون_نوت_فاوند_EXIT_CODE` | `git_review.cmd.ReviewInformationNotFound.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_سيمبوليك_ريف_فيليد_EXIT_CODE` | `git_review.cmd.SymbolicRefFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_ضبط_وبستريم_برانتش_فيليد_EXIT_CODE` | `git_review.cmd.SetUpstreamBranchFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_فور_يتش_ريف_فيليد_EXIT_CODE` | `git_review.cmd.ForEachRefFailed.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_فيربوس` | `git_review.cmd.VERBOSE` | ثابت |
| `جيت_ريفيو_كمد_كانوت_بارس_افتح_تشانجيسيتس_EXIT_CODE` | `git_review.cmd.CannotParseOpenChangesets.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_كانوت_كويري_افتح_تشانجيسيتس_EXIT_CODE` | `git_review.cmd.CannotQueryOpenChangesets.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_كانوت_كويري_باتش_ضبط_EXIT_CODE` | `git_review.cmd.CannotQueryPatchSet.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_كانوت_ينستال_هوك_EXIT_CODE` | `git_review.cmd.CannotInstallHook.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_كوبيريغت` | `git_review.cmd.COPYRIGHT` | ثابت |
| `جيت_ريفيو_كمد_كوستوم_سكريبت_استثناء_EXIT_CODE` | `git_review.cmd.CustomScriptException.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_كونفيجدير` | `git_review.cmd.CONFIGDIR` | ثابت |
| `جيت_ريفيو_كمد_مالفورميد_ينبوت_EXIT_CODE` | `git_review.cmd.MalformedInput.EXIT_CODE` | ثابت |
| `جيت_ريفيو_كمد_ينفاليد_باتشسيتس_إلى_كومبار_EXIT_CODE` | `git_review.cmd.InvalidPatchsetsToCompare.EXIT_CODE` | ثابت |
| `جيت_ريفيو_هوكس_كوميت_MSG` | `git_review.hooks.COMMIT_MSG` | ثابت |
