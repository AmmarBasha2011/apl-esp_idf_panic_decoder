"""مولّد تلقائياً — مكتبة esp_idf_panic_decoder لـ APL.

مكتبة esp_idf_panic_decoder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esp_idf_panic_decoder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESP_IDF_PANIC_DECODER_FUNCS = {
    "يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ريد_برينت": "esp_idf_panic_decoder.output_helpers.red_print",
    "يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير": "esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder",
    "يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير_بروسيس_بانيك_اوتبوت": "esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder.process_panic_output",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير": "esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بارس_ادر_2_سطر_اوتبوت": "esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.parse_addr2line_output",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بيرفورم_ادر_2_سطر": "esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.perform_addr2line",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ترانسلات_ادريسيس": "esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.translate_addresses",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ديكود_ادريس": "esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.decode_address",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_لوكاتيون": "esp_idf_panic_decoder.pc_address_decoder.PcAddressLocation",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير": "esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher",
    "يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير_هل_يكسيكوتابل_ادريس": "esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher.is_executable_address",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بارس_يدف_ريسكف_بانيك_اوتبوت": "esp_idf_panic_decoder.gdb_panic_server.parse_idf_riscv_panic_output",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بانيك_معلومات": "esp_idf_panic_decoder.gdb_panic_server.PanicInfo",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بويلد_ريسكف_بانيك_اوتبوت_بارسير": "esp_idf_panic_decoder.gdb_panic_server.build_riscv_panic_output_parser",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير": "esp_idf_panic_decoder.gdb_panic_server.GdbServer",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير_شغّل": "esp_idf_panic_decoder.gdb_panic_server.GdbServer.run",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جلب_ستاك_ادر_اند_بيانات": "esp_idf_panic_decoder.gdb_panic_server.get_stack_addr_and_data",
    "يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_مين": "esp_idf_panic_decoder.gdb_panic_server.main",
}

ESP_IDF_PANIC_DECODER_CONSTS = {
    "يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_RED": "esp_idf_panic_decoder.output_helpers.ANSI_RED",
    "يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_نورمال": "esp_idf_panic_decoder.output_helpers.ANSI_NORMAL",
}

IMPORT_MODULES = ['esp_idf_panic_decoder', 'esp_idf_panic_decoder.gdb_panic_server', 'esp_idf_panic_decoder.output_helpers', 'esp_idf_panic_decoder.panic_output_decoder', 'esp_idf_panic_decoder.pc_address_decoder', 'esp_idf_panic_decoder.pc_address_matcher']
IMPORT_CHECK = r"(?<![\w.])(?:esp_idf_panic_decoder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESP_IDF_PANIC_DECODER_HELP = [
    "# esp_idf_panic_decoder - مكتبة esp_idf_panic_decoder للغة APL",
]

_ESP_IDF_PANIC_DECODER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esp_idf_panic_decoder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESP_IDF_PANIC_DECODER_CONSTS:
        return ESP_IDF_PANIC_DECODER_CONSTS[word]
    if word in ESP_IDF_PANIC_DECODER_FUNCS:
        return ESP_IDF_PANIC_DECODER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESP_IDF_PANIC_DECODER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESP_IDF_PANIC_DECODER_TOKEN.sub(_esp_idf_panic_decoder_replace, text)
