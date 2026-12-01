"""مولّد تلقائياً — مكتبة prettytable لـ APL.

جداول نصية جميلة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prettytable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRETTYTABLE_FUNCS = {
    "برتي_تيبل_بريتيتابل_H_رول_ستيل": "prettytable.prettytable.HRuleStyle",
    "برتي_تيبل_بريتيتابل_V_رول_ستيل": "prettytable.prettytable.VRuleStyle",
    "برتي_تيبل_بريتيتابل_بريتي_تابل": "prettytable.prettytable.PrettyTable",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_أضف_اوتوينديكس": "prettytable.prettytable.PrettyTable.add_autoindex",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_أضف_ديفيدير": "prettytable.prettytable.PrettyTable.add_divider",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_أضف_رو": "prettytable.prettytable.PrettyTable.add_row",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_أضف_روس": "prettytable.prettytable.PrettyTable.add_rows",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_أضف_كولومن": "prettytable.prettytable.PrettyTable.add_column",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_امسح": "prettytable.prettytable.PrettyTable.clear",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_امسح_روس": "prettytable.prettytable.PrettyTable.clear_rows",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_انسخ": "prettytable.prettytable.PrettyTable.copy",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_باجينات": "prettytable.prettytable.PrettyTable.paginate",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_جسون_نص": "prettytable.prettytable.PrettyTable.get_json_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_فورماتيد_نص": "prettytable.prettytable.PrettyTable.get_formatted_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_كسف_نص": "prettytable.prettytable.PrettyTable.get_csv_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_لاتيكس_نص": "prettytable.prettytable.PrettyTable.get_latex_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_ميدياويكي_نص": "prettytable.prettytable.PrettyTable.get_mediawiki_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_نص": "prettytable.prettytable.PrettyTable.get_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_جلب_هتمل_نص": "prettytable.prettytable.PrettyTable.get_html_string",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_ديل_رو": "prettytable.prettytable.PrettyTable.del_row",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_ديل_كولومن": "prettytable.prettytable.PrettyTable.del_column",
    "برتي_تيبل_بريتيتابل_بريتي_تابل_ضبط_ستيل": "prettytable.prettytable.PrettyTable.set_style",
    "برتي_تيبل_بريتيتابل_تابل_ستيل": "prettytable.prettytable.TableStyle",
    "برتي_تيبل_بريتيتابل_تابل_هاندلير": "prettytable.prettytable.TableHandler",
    "برتي_تيبل_بريتيتابل_فروم_جسون": "prettytable.prettytable.from_json",
    "برتي_تيبل_بريتيتابل_فروم_دب_كورسور": "prettytable.prettytable.from_db_cursor",
    "برتي_تيبل_بريتيتابل_فروم_كسف": "prettytable.prettytable.from_csv",
    "برتي_تيبل_بريتيتابل_فروم_ميدياويكي": "prettytable.prettytable.from_mediawiki",
    "برتي_تيبل_بريتيتابل_فروم_هتمل": "prettytable.prettytable.from_html",
    "برتي_تيبل_بريتيتابل_فروم_هتمل_واحد": "prettytable.prettytable.from_html_one",
    "برتي_تيبل_بريتيتابل_وبسيرفابل_قاموس": "prettytable.prettytable.ObservableDict",
    "برتي_تيبل_كولورتابل_ثيم": "prettytable.colortable.Theme",
    "برتي_تيبل_كولورتابل_ثيم_فورمات_كود": "prettytable.colortable.Theme.format_code",
    "برتي_تيبل_كولورتابل_ثيميس": "prettytable.colortable.Themes",
    "برتي_تيبل_كولورتابل_كولور_تابل": "prettytable.colortable.ColorTable",
    "برتي_تيبل_كولورتابل_كولور_تابل_جلب_نص": "prettytable.colortable.ColorTable.get_string",
    "برتي_تيبل_كولورتابل_كولور_تابل_حدّث_ثيم": "prettytable.colortable.ColorTable.update_theme",
}

PRETTYTABLE_CONSTS = {
    "برتي_تيبل_TYPE_تشيكينج": "prettytable.TYPE_CHECKING",
    "برتي_تيبل_بريتيتابل_BASE_ALIGN_VALUE": "prettytable.prettytable.BASE_ALIGN_VALUE",
    "برتي_تيبل_بريتيتابل_H_رول_ستيل_ALL": "prettytable.prettytable.HRuleStyle.ALL",
    "برتي_تيبل_بريتيتابل_H_رول_ستيل_FRAME": "prettytable.prettytable.HRuleStyle.FRAME",
    "برتي_تيبل_بريتيتابل_H_رول_ستيل_NONE": "prettytable.prettytable.HRuleStyle.NONE",
    "برتي_تيبل_بريتيتابل_H_رول_ستيل_هيدير": "prettytable.prettytable.HRuleStyle.HEADER",
    "برتي_تيبل_بريتيتابل_TYPE_تشيكينج": "prettytable.prettytable.TYPE_CHECKING",
    "برتي_تيبل_بريتيتابل_V_رول_ستيل_ALL": "prettytable.prettytable.VRuleStyle.ALL",
    "برتي_تيبل_بريتيتابل_V_رول_ستيل_FRAME": "prettytable.prettytable.VRuleStyle.FRAME",
    "برتي_تيبل_بريتيتابل_V_رول_ستيل_NONE": "prettytable.prettytable.VRuleStyle.NONE",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_PLAIN_كولومنس": "prettytable.prettytable.TableStyle.PLAIN_COLUMNS",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_RST": "prettytable.prettytable.TableStyle.RST",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_افتراضي": "prettytable.prettytable.TableStyle.DEFAULT",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_داوبل_بوردير": "prettytable.prettytable.TableStyle.DOUBLE_BORDER",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_سينجل_بوردير": "prettytable.prettytable.TableStyle.SINGLE_BORDER",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_عشوائي": "prettytable.prettytable.TableStyle.RANDOM",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_ماركدون": "prettytable.prettytable.TableStyle.MARKDOWN",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_مسورد_فريندلي": "prettytable.prettytable.TableStyle.MSWORD_FRIENDLY",
    "برتي_تيبل_بريتيتابل_تابل_ستيل_ورجمود": "prettytable.prettytable.TableStyle.ORGMODE",
    "برتي_تيبل_كولورتابل_RESET_CODE": "prettytable.colortable.RESET_CODE",
    "برتي_تيبل_كولورتابل_TYPE_تشيكينج": "prettytable.colortable.TYPE_CHECKING",
}

IMPORT_MODULES = ['prettytable', 'prettytable.colortable', 'prettytable.prettytable']
IMPORT_CHECK = r"(?<![\w.])(?:prettytable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRETTYTABLE_HELP = [
    "# prettytable - جداول نصية جميلة",
]

_PRETTYTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prettytable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRETTYTABLE_CONSTS:
        return PRETTYTABLE_CONSTS[word]
    if word in PRETTYTABLE_FUNCS:
        return PRETTYTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRETTYTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRETTYTABLE_TOKEN.sub(_prettytable_replace, text)
