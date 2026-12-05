"""مولّد تلقائياً — مكتبة uroman لـ APL.

مكتبة uroman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية uroman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UROMAN_FUNCS = {
    "ورومان_ورومان_آخر_تشر": "uroman.uroman.last_chr",
    "ورومان_ورومان_أضف_نون_لاشيء_إلى_قاموس": "uroman.uroman.add_non_none_to_dict",
    "ورومان_ورومان_أول_نون_لاشيء": "uroman.uroman.first_non_none",
    "ورومان_ورومان_أي_نوت_لاشيء": "uroman.uroman.any_not_none",
    "ورومان_ورومان_ارجس_جلب": "uroman.uroman.args_get",
    "ورومان_ورومان_تشر_اسم": "uroman.uroman.chr_name",
    "ورومان_ورومان_تيمير": "uroman.uroman.timer",
    "ورومان_ورومان_ديكوت_نص": "uroman.uroman.dequote_string",
    "ورومان_ورومان_روبوست_نص_إلى_نوم": "uroman.uroman.robust_str_to_num",
    "ورومان_ورومان_روم_رول": "uroman.uroman.RomRule",
    "ورومان_ورومان_روم_فورمات": "uroman.uroman.RomFormat",
    "ورومان_ورومان_سكريبت": "uroman.uroman.Script",
    "ورومان_ورومان_سلوت_قيمة_ين_داوبل_كولون_ديل_قائمة": "uroman.uroman.slot_value_in_double_colon_del_list",
    "ورومان_ورومان_فراكتيون_حرف_2_فراكتيون": "uroman.uroman.fraction_char2fraction",
    "ورومان_ورومان_قاموس_كلاس": "uroman.uroman.DictClass",
    "ورومان_ورومان_لاتيك": "uroman.uroman.Lattice",
    "ورومان_ورومان_لاتيك_أضف_أرقام": "uroman.uroman.Lattice.add_numbers",
    "ورومان_ورومان_لاتيك_أضف_افتراضي_ابوجيدا_فويل": "uroman.uroman.Lattice.add_default_abugida_vowel",
    "ورومان_ورومان_لاتيك_أضف_التيرناتيفيس": "uroman.uroman.Lattice.add_alternatives",
    "ورومان_ورومان_لاتيك_أضف_بريل_أرقام": "uroman.uroman.Lattice.add_braille_numbers",
    "ورومان_ورومان_لاتيك_أضف_بريل_رقم": "uroman.uroman.Lattice.add_braille_number",
    "ورومان_ورومان_لاتيك_أضف_جديد_يدج": "uroman.uroman.Lattice.add_new_edge",
    "ورومان_ورومان_لاتيك_أضف_روم_فال_باك_سينجليس": "uroman.uroman.Lattice.add_rom_fall_back_singles",
    "ورومان_ورومان_لاتيك_أضف_رومانيزاتيون": "uroman.uroman.Lattice.add_romanization",
    "ورومان_ورومان_لاتيك_أضف_يدج": "uroman.uroman.Lattice.add_edge",
    "ورومان_ورومان_لاتيك_بريب_بريل": "uroman.uroman.Lattice.prep_braille",
    "ورومان_ورومان_لاتيك_بريل_ديجيت": "uroman.uroman.Lattice.braille_digit",
    "ورومان_ورومان_لاتيك_بيست_روم_يدج_مسار": "uroman.uroman.Lattice.best_rom_edge_path",
    "ورومان_ورومان_لاتيك_بيست_يدج_ين_سبان": "uroman.uroman.Lattice.best_edge_in_span",
    "ورومان_ورومان_لاتيك_بيست_يسار_نيغبور_يدج": "uroman.uroman.Lattice.best_left_neighbor_edge",
    "ورومان_ورومان_لاتيك_بيست_يمين_نيغبور_يدج": "uroman.uroman.Lattice.best_right_neighbor_edge",
    "ورومان_ورومان_لاتيك_بيك_تيبيتان_فويل_يدج": "uroman.uroman.Lattice.pick_tibetan_vowel_edge",
    "ورومان_ورومان_لاتيك_تشيك_فور_سكريبتس": "uroman.uroman.Lattice.check_for_scripts",
    "ورومان_ورومان_لاتيك_جد_روم_يدج_مسار_باكواردس": "uroman.uroman.Lattice.find_rom_edge_path_backwards",
    "ورومان_ورومان_لاتيك_حدّث_يدج_قائمة": "uroman.uroman.Lattice.update_edge_list",
    "ورومان_ورومان_لاتيك_حرف_هل_بريل": "uroman.uroman.Lattice.char_is_braille",
    "ورومان_ورومان_لاتيك_حرف_هل_ريجولار_ليتير": "uroman.uroman.Lattice.char_is_regular_letter",
    "ورومان_ورومان_لاتيك_حرف_هل_سوبجوينيد_ليتير": "uroman.uroman.Lattice.char_is_subjoined_letter",
    "ورومان_ورومان_لاتيك_حرف_هل_فويل_سيجن": "uroman.uroman.Lattice.char_is_vowel_sign",
    "ورومان_ورومان_لاتيك_حرف_هل_ليتير": "uroman.uroman.Lattice.char_is_letter",
    "ورومان_ورومان_لاتيك_حرف_هل_ليتير_ور_فويل_سيجن": "uroman.uroman.Lattice.char_is_letter_or_vowel_sign",
    "ورومان_ورومان_لاتيك_ديكومب_روم": "uroman.uroman.Lattice.decomp_rom",
    "ورومان_ورومان_لاتيك_رومانيزاتيون_حسب_أول_رول": "uroman.uroman.Lattice.romanization_by_first_rule",
    "ورومان_ورومان_لاتيك_سيمبل_توب_رومانيزاتيون_كانديدات_فور_سبان": "uroman.uroman.Lattice.simple_top_romanization_candidate_for_span",
    "ورومان_ورومان_لاتيك_سيمبل_مرتب_رومانيزاتيون_كانديداتيس_فور_سبان": "uroman.uroman.Lattice.simple_sorted_romanization_candidates_for_span",
    "ورومان_ورومان_لاتيك_كاند_هل_فاليد": "uroman.uroman.Lattice.cand_is_valid",
    "ورومان_ورومان_لاتيك_كل_يدجيس": "uroman.uroman.Lattice.all_edges",
    "ورومان_ورومان_لاتيك_هل_جاب_نول_يدج": "uroman.uroman.Lattice.is_gap_null_edge",
    "ورومان_ورومان_لاتيك_هل_عند_بدء_من_كلمة": "uroman.uroman.Lattice.is_at_start_of_word",
    "ورومان_ورومان_لاتيك_هل_عند_نهاية_من_سيلابل": "uroman.uroman.Lattice.is_at_end_of_syllable",
    "ورومان_ورومان_لاتيك_هل_عند_نهاية_من_كلمة": "uroman.uroman.Lattice.is_at_end_of_word",
    "ورومان_ورومان_لاتيك_يدج_مسار_إلى_سورف": "uroman.uroman.Lattice.edge_path_to_surf",
    "ورومان_ورومان_لاتيك_يدج_هل_ديجيت": "uroman.uroman.Lattice.edge_is_digit",
    "ورومان_ورومان_لاتيك_يكسباند_روم_ويث_سبيسيال_تشارس": "uroman.uroman.Lattice.expand_rom_with_special_chars",
    "ورومان_ورومان_مين": "uroman.uroman.main",
    "ورومان_ورومان_نوم_يدج": "uroman.uroman.NumEdge",
    "ورومان_ورومان_نوم_يدج_حدّث": "uroman.uroman.NumEdge.update",
    "ورومان_ورومان_ود_نوميريك": "uroman.uroman.ud_numeric",
    "ورومان_ورومان_ورومان": "uroman.uroman.Uroman",
    "ورومان_ورومان_ورومان_أضف_حرف_إلى_ريبويلد_ونيكود_بيانات_قاموس": "uroman.uroman.Uroman.add_char_to_rebuild_unicode_data_dict",
    "ورومان_ورومان_ورومان_ابلي_أي_وفسيت_إلى_مخزّن_روم_نتيجة": "uroman.uroman.Uroman.apply_any_offset_to_cached_rom_result",
    "ورومان_ورومان_ورومان_افتراضي_بيانات_دير": "uroman.uroman.Uroman.default_data_dir",
    "ورومان_ورومان_ورومان_تشر_اسم": "uroman.uroman.Uroman.chr_name",
    "ورومان_ورومان_ورومان_تشر_سكريبت_اسم": "uroman.uroman.Uroman.chr_script_name",
    "ورومان_ورومان_ورومان_تيست_اوتبوت_من_سيليكتيد_سكريبتس_اند_روم_روليس": "uroman.uroman.Uroman.test_output_of_selected_scripts_and_rom_rules",
    "ورومان_ورومان_ورومان_تيست_رومانيزاتيون": "uroman.uroman.Uroman.test_romanization",
    "ورومان_ورومان_ورومان_ثانية_روم_صفّي": "uroman.uroman.Uroman.second_rom_filter",
    "ورومان_ورومان_ورومان_حرف_هل_سباك_سيباراتور": "uroman.uroman.Uroman.char_is_space_separator",
    "ورومان_ورومان_ورومان_حرف_هل_فورمات_حرف": "uroman.uroman.Uroman.char_is_format_char",
    "ورومان_ورومان_ورومان_حرف_هل_نونسباسينج_مارك": "uroman.uroman.Uroman.char_is_nonspacing_mark",
    "ورومان_ورومان_ورومان_حمّل_تشينيس_بينين_ملف": "uroman.uroman.Uroman.load_chinese_pinyin_file",
    "ورومان_ورومان_ورومان_حمّل_روم_ملف": "uroman.uroman.Uroman.load_rom_file",
    "ورومان_ورومان_ورومان_حمّل_ريساورك_فيليس": "uroman.uroman.Uroman.load_resource_files",
    "ورومان_ورومان_ورومان_حمّل_سكريبت_ملف": "uroman.uroman.Uroman.load_script_file",
    "ورومان_ورومان_ورومان_حمّل_نوم_بروبس": "uroman.uroman.Uroman.load_num_props",
    "ورومان_ورومان_ورومان_حمّل_ونيكود_بيانات_بروبس": "uroman.uroman.Uroman.load_unicode_data_props",
    "ورومان_ورومان_ورومان_دي_اكسينت_بينين": "uroman.uroman.Uroman.de_accent_pinyin",
    "ورومان_ورومان_ورومان_ديكود_ونيكود_يسكابيس": "uroman.uroman.Uroman.decode_unicode_escapes",
    "ورومان_ورومان_ورومان_روم_رول_قيمة": "uroman.uroman.Uroman.rom_rule_value",
    "ورومان_ورومان_ورومان_رومانيز_ملف": "uroman.uroman.Uroman.romanize_file",
    "ورومان_ورومان_ورومان_رومانيز_نص": "uroman.uroman.Uroman.romanize_string",
    "ورومان_ورومان_ورومان_رومانيز_نص_كور": "uroman.uroman.Uroman.romanize_string_core",
    "ورومان_ورومان_ورومان_ريبويلد_نوم_بروبس": "uroman.uroman.Uroman.rebuild_num_props",
    "ورومان_ورومان_ورومان_ريبويلد_ونيكود_بيانات_بروبس": "uroman.uroman.Uroman.rebuild_unicode_data_props",
    "ورومان_ورومان_ورومان_ريجيستير_س_بريفيكس": "uroman.uroman.Uroman.register_s_prefix",
    "ورومان_ورومان_ورومان_ريسيت_ذاكرة_مؤقتة": "uroman.uroman.Uroman.reset_cache",
    "ورومان_ورومان_ورومان_نوم_قيمة": "uroman.uroman.Uroman.num_value",
    "ورومان_ورومان_ورومان_ونيكود_عشري_2_فراكتيون": "uroman.uroman.Uroman.unicode_float2fraction",
    "ورومان_ورومان_ورومان_ونيكود_هانجول_رومانيزاتيون": "uroman.uroman.Uroman.unicode_hangul_romanization",
    "ورومان_ورومان_ورومان_يكستراكت_سكريبت_اسم": "uroman.uroman.Uroman.extract_script_name",
    "ورومان_ورومان_يدج": "uroman.uroman.Edge",
    "ورومان_ورومان_يدج_جسون": "uroman.uroman.Edge.json",
    "ورومان_ورومان_يدج_جسون_نص": "uroman.uroman.Edge.json_str",
    "ورومان_ورومان_يملك_قيمة_ين_داوبل_كولون_ديل_قائمة": "uroman.uroman.has_value_in_double_colon_del_list",
}

UROMAN_CONSTS = {
    "ورومان_ورومان_افتراضي_ROM_MAX_CACHE_SIZE": "uroman.uroman.DEFAULT_ROM_MAX_CACHE_SIZE",
    "ورومان_ورومان_بروفيل_FLAG": "uroman.uroman.PROFILE_FLAG",
}

IMPORT_MODULES = ['uroman', 'uroman.uroman']
IMPORT_CHECK = r"(?<![\w.])(?:uroman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UROMAN_HELP = [
    "# uroman - مكتبة uroman للغة APL",
]

_UROMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _uroman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UROMAN_CONSTS:
        return UROMAN_CONSTS[word]
    if word in UROMAN_FUNCS:
        return UROMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UROMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UROMAN_TOKEN.sub(_uroman_replace, text)
