"""مولّد تلقائياً — مكتبة git_review لـ APL.

مكتبة git_review للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية git_review، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIT_REVIEW_FUNCS = {
    "جيت_ريفيو_كمد_أضف_ريموت": "git_review.cmd.add_remote",
    "جيت_ريفيو_كمد_إعداد": "git_review.cmd.Config",
    "جيت_ريفيو_كمد_ابورت_ريباس": "git_review.cmd.abort_rebase",
    "جيت_ريفيو_كمد_احذف_برانتش_فيليد": "git_review.cmd.DeleteBranchFailed",
    "جيت_ريفيو_كمد_اسيرت_فاليد_ريفيويرس": "git_review.cmd.assert_valid_reviewers",
    "جيت_ريفيو_كمد_اسيرت_فاليد_هاشتاجس": "git_review.cmd.assert_valid_hashtags",
    "جيت_ريفيو_كمد_اسيرت_فاليد_وهيتيسباك": "git_review.cmd.assert_valid_whitespace",
    "جيت_ريفيو_كمد_اسيرت_واحد_تشانج": "git_review.cmd.assert_one_change",
    "جيت_ريفيو_كمد_الياس_ورل": "git_review.cmd.alias_url",
    "جيت_ريفيو_كمد_باتش_ضبط_جيت_تشيريبيك_فيليد": "git_review.cmd.PatchSetGitCherrypickFailed",
    "جيت_ريفيو_كمد_باتش_ضبط_جيت_فيتش_فيليد": "git_review.cmd.PatchSetGitFetchFailed",
    "جيت_ريفيو_كمد_باتش_ضبط_نوت_فاوند": "git_review.cmd.PatchSetNotFound",
    "جيت_ريفيو_كمد_بارس_تراكينج": "git_review.cmd.parse_tracking",
    "جيت_ريفيو_كمد_بارس_جيريت_سش_بارامس_فروم_جيت_ورل": "git_review.cmd.parse_gerrit_ssh_params_from_git_url",
    "جيت_ريفيو_كمد_بارس_ريفيو_رقم": "git_review.cmd.parse_review_number",
    "جيت_ريفيو_كمد_برانتش_تراكينج_ميسماتش": "git_review.cmd.BranchTrackingMismatch",
    "جيت_ريفيو_كمد_برينتوراب": "git_review.cmd.printwrap",
    "جيت_ريفيو_كمد_بوبولات_ريوريتيس": "git_review.cmd.populate_rewrites",
    "جيت_ريفيو_كمد_بويلد_ريفيو_رقم": "git_review.cmd.build_review_number",
    "جيت_ريفيو_كمد_تشانج_ضبط_استثناء": "git_review.cmd.ChangeSetException",
    "جيت_ريفيو_كمد_تشيريبيك_ريفيو": "git_review.cmd.cherrypick_review",
    "جيت_ريفيو_كمد_تشيك_ريموت": "git_review.cmd.check_remote",
    "جيت_ريفيو_كمد_تشيك_كولور_سوبورت": "git_review.cmd.check_color_support",
    "جيت_ريفيو_كمد_تشيك_وس_كولور_اوتبوت": "git_review.cmd.check_use_color_output",
    "جيت_ريفيو_كمد_تشيكاوت_باك_يكسيستينج_برانتش_فيليد": "git_review.cmd.CheckoutBackExistingBranchFailed",
    "جيت_ريفيو_كمد_تشيكاوت_جديد_برانتش_فيليد": "git_review.cmd.CheckoutNewBranchFailed",
    "جيت_ريفيو_كمد_تشيكاوت_ريفيو": "git_review.cmd.checkout_review",
    "جيت_ريفيو_كمد_تشيكاوت_يكسيستينج_برانتش_فيليد": "git_review.cmd.CheckoutExistingBranchFailed",
    "جيت_ريفيو_كمد_تيست_ريموت_ورل": "git_review.cmd.test_remote_url",
    "جيت_ريفيو_كمد_جلب_برانتش_اسم": "git_review.cmd.get_branch_name",
    "جيت_ريفيو_كمد_جلب_جيت_فيرسيون": "git_review.cmd.get_git_version",
    "جيت_ريفيو_كمد_جلب_ريموت_ورل": "git_review.cmd.get_remote_url",
    "جيت_ريفيو_كمد_جلب_فيرسيون": "git_review.cmd.get_version",
    "جيت_ريفيو_كمد_جيت_إعداد_استثناء": "git_review.cmd.GitConfigException",
    "جيت_ريفيو_كمد_جيت_إعداد_جلب_قيمة": "git_review.cmd.git_config_get_value",
    "جيت_ريفيو_كمد_جيت_جلب_هوكس_مسار": "git_review.cmd.git_get_hooks_path",
    "جيت_ريفيو_كمد_جيت_ديريكتوريس": "git_review.cmd.git_directories",
    "جيت_ريفيو_كمد_جيت_ديريكتوريس_استثناء": "git_review.cmd.GitDirectoriesException",
    "جيت_ريفيو_كمد_جيت_ريفيو_استثناء": "git_review.cmd.GitReviewException",
    "جيت_ريفيو_كمد_جيت_كريدينتيالس": "git_review.cmd.git_credentials",
    "جيت_ريفيو_كمد_جيريت_كونيكتيون_استثناء": "git_review.cmd.GerritConnectionException",
    "جيت_ريفيو_كمد_حدّث_ريموت": "git_review.cmd.update_remote",
    "جيت_ريفيو_كمد_حمّل_إعداد_ملف": "git_review.cmd.load_config_file",
    "جيت_ريفيو_كمد_ريباس_تشانجيس": "git_review.cmd.rebase_changes",
    "جيت_ريفيو_كمد_ريسولف_تراكينج": "git_review.cmd.resolve_tracking",
    "جيت_ريفيو_كمد_ريسيت_كيب_فيليد": "git_review.cmd.ResetKeepFailed",
    "جيت_ريفيو_كمد_ريفيو": "git_review.cmd.Review",
    "جيت_ريفيو_كمد_ريفيو_نوت_فاوند": "git_review.cmd.ReviewNotFound",
    "جيت_ريفيو_كمد_ريفيو_ينفورماتيون_نوت_فاوند": "git_review.cmd.ReviewInformationNotFound",
    "جيت_ريفيو_كمد_ريفيوس_برينتير": "git_review.cmd.ReviewsPrinter",
    "جيت_ريفيو_كمد_ريفيوس_برينتير_أضف_ريفيو": "git_review.cmd.ReviewsPrinter.add_review",
    "جيت_ريفيو_كمد_ريفيوس_برينتير_برينت_ريفيو": "git_review.cmd.ReviewsPrinter.print_review",
    "جيت_ريفيو_كمد_ريفيوس_برينتير_دو_برينت": "git_review.cmd.ReviewsPrinter.do_print",
    "جيت_ريفيو_كمد_سيمبوليك_ريف_فيليد": "git_review.cmd.SymbolicRefFailed",
    "جيت_ريفيو_كمد_شغّل_كوستوم_سكريبت": "git_review.cmd.run_custom_script",
    "جيت_ريفيو_كمد_شغّل_كوماند": "git_review.cmd.run_command",
    "جيت_ريفيو_كمد_شغّل_كوماند_ستاتوس": "git_review.cmd.run_command_status",
    "جيت_ريفيو_كمد_شغّل_كوماند_يكسك": "git_review.cmd.run_command_exc",
    "جيت_ريفيو_كمد_شغّل_هتب_يكسك": "git_review.cmd.run_http_exc",
    "جيت_ريفيو_كمد_ضبط_كولور_اوتبوت": "git_review.cmd.set_color_output",
    "جيت_ريفيو_كمد_ضبط_هوكس_كوميت_مسج": "git_review.cmd.set_hooks_commit_msg",
    "جيت_ريفيو_كمد_ضبط_وبستريم_برانتش_فيليد": "git_review.cmd.SetUpstreamBranchFailed",
    "جيت_ريفيو_كمد_فور_يتش_ريف_فيليد": "git_review.cmd.ForEachRefFailed",
    "جيت_ريفيو_كمد_فيتش_ريفيو": "git_review.cmd.fetch_review",
    "جيت_ريفيو_كمد_فينيش_برانتش": "git_review.cmd.finish_branch",
    "جيت_ريفيو_كمد_قائمة_ريفيوس": "git_review.cmd.list_reviews",
    "جيت_ريفيو_كمد_كانوت_بارس_افتح_تشانجيسيتس": "git_review.cmd.CannotParseOpenChangesets",
    "جيت_ريفيو_كمد_كانوت_كويري_افتح_تشانجيسيتس": "git_review.cmd.CannotQueryOpenChangesets",
    "جيت_ريفيو_كمد_كانوت_كويري_باتش_ضبط": "git_review.cmd.CannotQueryPatchSet",
    "جيت_ريفيو_كمد_كانوت_ينستال_هوك": "git_review.cmd.CannotInstallHook",
    "جيت_ريفيو_كمد_كوستوم_سكريبت_استثناء": "git_review.cmd.CustomScriptException",
    "جيت_ريفيو_كمد_كولورس": "git_review.cmd.colors",
    "جيت_ريفيو_كمد_كوماند_فيليد": "git_review.cmd.CommandFailed",
    "جيت_ريفيو_كمد_كومبار_ريفيو": "git_review.cmd.compare_review",
    "جيت_ريفيو_كمد_كونفيرت_منطقي": "git_review.cmd.convert_bool",
    "جيت_ريفيو_كمد_كويري_ريفيوس": "git_review.cmd.query_reviews",
    "جيت_ريفيو_كمد_كويري_ريفيوس_وفير_سش": "git_review.cmd.query_reviews_over_ssh",
    "جيت_ريفيو_كمد_كويري_ريفيوس_وفير_هتب": "git_review.cmd.query_reviews_over_http",
    "جيت_ريفيو_كمد_ماك_ريموت_ورل": "git_review.cmd.make_remote_url",
    "جيت_ريفيو_كمد_مالفورميد_ينبوت": "git_review.cmd.MalformedInput",
    "جيت_ريفيو_كمد_مين": "git_review.cmd.main",
    "جيت_ريفيو_كمد_هتب_كود_2_ريتورن_كود": "git_review.cmd.http_code_2_return_code",
    "جيت_ريفيو_كمد_وارن": "git_review.cmd.warn",
    "جيت_ريفيو_كمد_وندو_ريباس": "git_review.cmd.undo_rebase",
    "جيت_ريفيو_كمد_ينفاليد_باتشسيتس_إلى_كومبار": "git_review.cmd.InvalidPatchsetsToCompare",
}

GIT_REVIEW_CONSTS = {
    "جيت_ريفيو_كمد_LOCAL_MODE": "git_review.cmd.LOCAL_MODE",
    "جيت_ريفيو_كمد_USER_إعداد": "git_review.cmd.USER_CONFIG",
    "جيت_ريفيو_كمد_احذف_برانتش_فيليد_EXIT_CODE": "git_review.cmd.DeleteBranchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_باتش_ضبط_جيت_تشيريبيك_فيليد_EXIT_CODE": "git_review.cmd.PatchSetGitCherrypickFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_باتش_ضبط_جيت_فيتش_فيليد_EXIT_CODE": "git_review.cmd.PatchSetGitFetchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_باتش_ضبط_نوت_فاوند_EXIT_CODE": "git_review.cmd.PatchSetNotFound.EXIT_CODE",
    "جيت_ريفيو_كمد_برانتش_تراكينج_ميسماتش_EXIT_CODE": "git_review.cmd.BranchTrackingMismatch.EXIT_CODE",
    "جيت_ريفيو_كمد_تشيكاوت_باك_يكسيستينج_برانتش_فيليد_EXIT_CODE": "git_review.cmd.CheckoutBackExistingBranchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_تشيكاوت_جديد_برانتش_فيليد_EXIT_CODE": "git_review.cmd.CheckoutNewBranchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_تشيكاوت_يكسيستينج_برانتش_فيليد_EXIT_CODE": "git_review.cmd.CheckoutExistingBranchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_جلوبال_إعداد": "git_review.cmd.GLOBAL_CONFIG",
    "جيت_ريفيو_كمد_جيت_إعداد_استثناء_EXIT_CODE": "git_review.cmd.GitConfigException.EXIT_CODE",
    "جيت_ريفيو_كمد_جيت_ديريكتوريس_استثناء_EXIT_CODE": "git_review.cmd.GitDirectoriesException.EXIT_CODE",
    "جيت_ريفيو_كمد_جيت_ريفيو_استثناء_EXIT_CODE": "git_review.cmd.GitReviewException.EXIT_CODE",
    "جيت_ريفيو_كمد_جيريت_كونيكتيون_استثناء_EXIT_CODE": "git_review.cmd.GerritConnectionException.EXIT_CODE",
    "جيت_ريفيو_كمد_حدّث": "git_review.cmd.UPDATE",
    "جيت_ريفيو_كمد_ريسيت_كيب_فيليد_EXIT_CODE": "git_review.cmd.ResetKeepFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_ريفيو_نوت_فاوند_EXIT_CODE": "git_review.cmd.ReviewNotFound.EXIT_CODE",
    "جيت_ريفيو_كمد_ريفيو_ينفورماتيون_نوت_فاوند_EXIT_CODE": "git_review.cmd.ReviewInformationNotFound.EXIT_CODE",
    "جيت_ريفيو_كمد_سيمبوليك_ريف_فيليد_EXIT_CODE": "git_review.cmd.SymbolicRefFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_ضبط_وبستريم_برانتش_فيليد_EXIT_CODE": "git_review.cmd.SetUpstreamBranchFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_فور_يتش_ريف_فيليد_EXIT_CODE": "git_review.cmd.ForEachRefFailed.EXIT_CODE",
    "جيت_ريفيو_كمد_فيربوس": "git_review.cmd.VERBOSE",
    "جيت_ريفيو_كمد_كانوت_بارس_افتح_تشانجيسيتس_EXIT_CODE": "git_review.cmd.CannotParseOpenChangesets.EXIT_CODE",
    "جيت_ريفيو_كمد_كانوت_كويري_افتح_تشانجيسيتس_EXIT_CODE": "git_review.cmd.CannotQueryOpenChangesets.EXIT_CODE",
    "جيت_ريفيو_كمد_كانوت_كويري_باتش_ضبط_EXIT_CODE": "git_review.cmd.CannotQueryPatchSet.EXIT_CODE",
    "جيت_ريفيو_كمد_كانوت_ينستال_هوك_EXIT_CODE": "git_review.cmd.CannotInstallHook.EXIT_CODE",
    "جيت_ريفيو_كمد_كوبيريغت": "git_review.cmd.COPYRIGHT",
    "جيت_ريفيو_كمد_كوستوم_سكريبت_استثناء_EXIT_CODE": "git_review.cmd.CustomScriptException.EXIT_CODE",
    "جيت_ريفيو_كمد_كونفيجدير": "git_review.cmd.CONFIGDIR",
    "جيت_ريفيو_كمد_مالفورميد_ينبوت_EXIT_CODE": "git_review.cmd.MalformedInput.EXIT_CODE",
    "جيت_ريفيو_كمد_ينفاليد_باتشسيتس_إلى_كومبار_EXIT_CODE": "git_review.cmd.InvalidPatchsetsToCompare.EXIT_CODE",
    "جيت_ريفيو_هوكس_كوميت_MSG": "git_review.hooks.COMMIT_MSG",
}

IMPORT_MODULES = ['git_review', 'git_review.cmd', 'git_review.hooks']
IMPORT_CHECK = r"(?<![\w.])(?:git_review)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIT_REVIEW_HELP = [
    "# git_review - مكتبة git_review للغة APL",
]

_GIT_REVIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _git_review_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIT_REVIEW_CONSTS:
        return GIT_REVIEW_CONSTS[word]
    if word in GIT_REVIEW_FUNCS:
        return GIT_REVIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIT_REVIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIT_REVIEW_TOKEN.sub(_git_review_replace, text)
