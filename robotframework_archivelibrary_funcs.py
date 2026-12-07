"""مولّد تلقائياً — مكتبة robotframework_archivelibrary لـ APL.

مكتبة ArchiveLibrary للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ArchiveLibrary، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOTFRAMEWORK_ARCHIVELIBRARY_FUNCS = {
    "ارتشيف_ليبراري_ارتشيف_ليبراري": "ArchiveLibrary.ArchiveLibrary",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس": "ArchiveLibrary.keywords.ArchiveKeywords",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_إنشاء_اضمم_فروم_فيليس_ين_ديريكتوري": "ArchiveLibrary.keywords.ArchiveKeywords.create_zip_from_files_in_directory",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_إنشاء_تار_فروم_فيليس_ين_ديريكتوري": "ArchiveLibrary.keywords.ArchiveKeywords.create_tar_from_files_in_directory",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_ارتشيف_شاولد_يحتوي_ملف": "ArchiveLibrary.keywords.ArchiveKeywords.archive_should_contain_file",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_يكستراكت_اضمم_ملف": "ArchiveLibrary.keywords.ArchiveKeywords.extract_zip_file",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_يكستراكت_تار_ملف": "ArchiveLibrary.keywords.ArchiveKeywords.extract_tar_file",
    "ارتشيف_ليبراري_وتيلس_ارتشيف": "ArchiveLibrary.utils.Archive",
    "ارتشيف_ليبراري_وتيلس_ريتورن_فيليس_ليستس": "ArchiveLibrary.utils.return_files_lists",
    "ارتشيف_ليبراري_وتيلس_فك_الضم": "ArchiveLibrary.utils.Unzip",
    "ارتشيف_ليبراري_وتيلس_فك_الضم_يكستراكت": "ArchiveLibrary.utils.Unzip.extract",
    "ارتشيف_ليبراري_وتيلس_ونتار": "ArchiveLibrary.utils.Untar",
    "ارتشيف_ليبراري_وتيلس_ونتار_يكستراكت": "ArchiveLibrary.utils.Untar.extract",
}

ROBOTFRAMEWORK_ARCHIVELIBRARY_CONSTS = {
    "ارتشيف_ليبراري_ارتشيف_ليبراري_ROBOT_ليبراري_SCOPE": "ArchiveLibrary.ArchiveLibrary.ROBOT_LIBRARY_SCOPE",
    "ارتشيف_ليبراري_فيرسيون": "ArchiveLibrary.VERSION",
    "ارتشيف_ليبراري_فيرسيون_فيرسيون": "ArchiveLibrary.version.VERSION",
    "ارتشيف_ليبراري_كيوردس_ارتشيف_كيوردس_ROBOT_ليبراري_SCOPE": "ArchiveLibrary.keywords.ArchiveKeywords.ROBOT_LIBRARY_SCOPE",
}

IMPORT_MODULES = ['ArchiveLibrary', 'ArchiveLibrary.keywords', 'ArchiveLibrary.utils', 'ArchiveLibrary.version']
IMPORT_CHECK = r"(?<![\w.])(?:ArchiveLibrary)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOTFRAMEWORK_ARCHIVELIBRARY_HELP = [
    "# robotframework_archivelibrary - مكتبة ArchiveLibrary للغة APL",
]

_ROBOTFRAMEWORK_ARCHIVELIBRARY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robotframework_archivelibrary_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOTFRAMEWORK_ARCHIVELIBRARY_CONSTS:
        return ROBOTFRAMEWORK_ARCHIVELIBRARY_CONSTS[word]
    if word in ROBOTFRAMEWORK_ARCHIVELIBRARY_FUNCS:
        return ROBOTFRAMEWORK_ARCHIVELIBRARY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOTFRAMEWORK_ARCHIVELIBRARY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOTFRAMEWORK_ARCHIVELIBRARY_TOKEN.sub(_robotframework_archivelibrary_replace, text)
