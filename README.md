Last updated: 2026-12-05

# مكتبة esp_idf_panic_decoder للغة APL

مكتبة esp_idf_panic_decoder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `esp_idf_panic_decoder`.

## التثبيت

```
عمار مكتبة تحميل esp_idf_panic_decoder
```

أو من داخل مشروعك:

```apl
استورد esp_idf_panic_decoder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `esp_idf_panic_decoder`، فلازم تكون متسطبة:

```
pip install esp_idf_panic_decoder
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ريد_برينت` | `esp_idf_panic_decoder.output_helpers.red_print` | دالة |
| `يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير` | `esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder` | دالة |
| `يسب_يدف_بانيك_ديكودير_بانيك_اوتبوت_ديكودير_بانيك_اوتبوت_ديكودير_بروسيس_بانيك_اوتبوت` | `esp_idf_panic_decoder.panic_output_decoder.PanicOutputDecoder.process_panic_output` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بارس_ادر_2_سطر_اوتبوت` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.parse_addr2line_output` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_بيرفورم_ادر_2_سطر` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.perform_addr2line` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ترانسلات_ادريسيس` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.translate_addresses` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_ديكودير_ديكود_ادريس` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressDecoder.decode_address` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ديكودير_بك_ادريس_لوكاتيون` | `esp_idf_panic_decoder.pc_address_decoder.PcAddressLocation` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير` | `esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher` | دالة |
| `يسب_يدف_بانيك_ديكودير_بك_ادريس_ماتشير_بك_ادريس_ماتشير_هل_يكسيكوتابل_ادريس` | `esp_idf_panic_decoder.pc_address_matcher.PcAddressMatcher.is_executable_address` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بارس_يدف_ريسكف_بانيك_اوتبوت` | `esp_idf_panic_decoder.gdb_panic_server.parse_idf_riscv_panic_output` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بانيك_معلومات` | `esp_idf_panic_decoder.gdb_panic_server.PanicInfo` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_بويلد_ريسكف_بانيك_اوتبوت_بارسير` | `esp_idf_panic_decoder.gdb_panic_server.build_riscv_panic_output_parser` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير` | `esp_idf_panic_decoder.gdb_panic_server.GdbServer` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جدب_سيرفير_شغّل` | `esp_idf_panic_decoder.gdb_panic_server.GdbServer.run` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_جلب_ستاك_ادر_اند_بيانات` | `esp_idf_panic_decoder.gdb_panic_server.get_stack_addr_and_data` | دالة |
| `يسب_يدف_بانيك_ديكودير_جدب_بانيك_سيرفير_مين` | `esp_idf_panic_decoder.gdb_panic_server.main` | دالة |
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_RED` | `esp_idf_panic_decoder.output_helpers.ANSI_RED` | ثابت |
| `يسب_يدف_بانيك_ديكودير_اوتبوت_هيلبيرس_ANSI_نورمال` | `esp_idf_panic_decoder.output_helpers.ANSI_NORMAL` | ثابت |
