"""مولّد تلقائياً — مكتبة pymetallic لـ APL.

مكتبة pymetallic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymetallic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMETALLIC_FUNCS = {
    "بيميتاليك_جلب_افتراضي_ديفيك": "pymetallic.get_default_device",
    "بيميتاليك_سكريبتس_ديمو_مين": "pymetallic.scripts.demo.main",
    "بيميتاليك_سكريبتس_سموك_مين": "pymetallic.scripts.smoke.main",
    "بيميتاليك_كيرنيلس_جلب_كيرنيل_ساورك": "pymetallic.kernels.get_kernel_source",
    "بيميتاليك_ميتاليك_اسينك_بوفير_فروم_نومبي": "pymetallic.metallic.async_buffer_from_numpy",
    "بيميتاليك_ميتاليك_اقرأ_سكالار": "pymetallic.metallic.read_scalar",
    "بيميتاليك_ميتاليك_بليت_كوماند_ينكودير": "pymetallic.metallic.BlitCommandEncoder",
    "بيميتاليك_ميتاليك_بليت_كوماند_ينكودير_انسخ_فروم_بوفير": "pymetallic.metallic.BlitCommandEncoder.copy_from_buffer",
    "بيميتاليك_ميتاليك_بليت_كوماند_ينكودير_نهاية_ينكودينج": "pymetallic.metallic.BlitCommandEncoder.end_encoding",
    "بيميتاليك_ميتاليك_بوفير": "pymetallic.metallic.Buffer",
    "بيميتاليك_ميتاليك_بوفير_إلى_نومبي": "pymetallic.metallic.Buffer.to_numpy",
    "بيميتاليك_ميتاليك_بوفير_فروم_نومبي": "pymetallic.metallic.Buffer.from_numpy",
    "بيميتاليك_ميتاليك_ديفيك": "pymetallic.metallic.Device",
    "بيميتاليك_ميتاليك_ديفيك_اقرأ_سكالار": "pymetallic.metallic.Device.read_scalar",
    "بيميتاليك_ميتاليك_ديفيك_جلب_افتراضي_ديفيك": "pymetallic.metallic.Device.get_default_device",
    "بيميتاليك_ميتاليك_ديفيك_جلب_كل_ديفيسيس": "pymetallic.metallic.Device.get_all_devices",
    "بيميتاليك_ميتاليك_ديفيك_سوبورتس_شادير_باريسينتريك_كورديناتيس": "pymetallic.metallic.Device.supports_shader_barycentric_coordinates",
    "بيميتاليك_ميتاليك_ديفيك_ماك_بوفير": "pymetallic.metallic.Device.make_buffer",
    "بيميتاليك_ميتاليك_ديفيك_ماك_بوفير_فروم_نومبي": "pymetallic.metallic.Device.make_buffer_from_numpy",
    "بيميتاليك_ميتاليك_ديفيك_ماك_كوماند_كويوي": "pymetallic.metallic.Device.make_command_queue",
    "بيميتاليك_ميتاليك_ديفيك_ماك_كومبوت_بيبيلين_حالة": "pymetallic.metallic.Device.make_compute_pipeline_state",
    "بيميتاليك_ميتاليك_ديفيك_ماك_كيرنيل": "pymetallic.metallic.Device.make_kernel",
    "بيميتاليك_ميتاليك_ديفيك_ماك_ليبراري": "pymetallic.metallic.Device.make_library",
    "بيميتاليك_ميتاليك_سكالار_أضف": "pymetallic.metallic.scalar_add",
    "بيميتاليك_ميتاليك_سكالار_مولتيبلي": "pymetallic.metallic.scalar_multiply",
    "بيميتاليك_ميتاليك_شغّل_سيمبل_كومبوت_يكسامبل": "pymetallic.metallic.run_simple_compute_example",
    "بيميتاليك_ميتاليك_فونكتيون": "pymetallic.metallic.Function",
    "بيميتاليك_ميتاليك_فيل_و_32": "pymetallic.metallic.fill_u32",
    "بيميتاليك_ميتاليك_كوماند_بوفير": "pymetallic.metallic.CommandBuffer",
    "بيميتاليك_ميتاليك_كوماند_بوفير_انتظار_ونتيل_كومبليتيد": "pymetallic.metallic.CommandBuffer.wait_until_completed",
    "بيميتاليك_ميتاليك_كوماند_بوفير_جلب_ستاتوس": "pymetallic.metallic.CommandBuffer.get_status",
    "بيميتاليك_ميتاليك_كوماند_بوفير_كومبوت_كوماند_ينكودير": "pymetallic.metallic.CommandBuffer.compute_command_encoder",
    "بيميتاليك_ميتاليك_كوماند_بوفير_كوميت": "pymetallic.metallic.CommandBuffer.commit",
    "بيميتاليك_ميتاليك_كوماند_بوفير_ماك_بليت_كوماند_ينكودير": "pymetallic.metallic.CommandBuffer.make_blit_command_encoder",
    "بيميتاليك_ميتاليك_كوماند_بوفير_ماك_كومبوت_كوماند_ينكودير": "pymetallic.metallic.CommandBuffer.make_compute_command_encoder",
    "بيميتاليك_ميتاليك_كوماند_كويوي": "pymetallic.metallic.CommandQueue",
    "بيميتاليك_ميتاليك_كوماند_كويوي_ماك_كوماند_بوفير": "pymetallic.metallic.CommandQueue.make_command_buffer",
    "بيميتاليك_ميتاليك_كومبوت_بيبيلين_حالة": "pymetallic.metallic.ComputePipelineState",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير": "pymetallic.metallic.ComputeCommandEncoder",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_انتظار_ونتيل_كومبليتيد": "pymetallic.metallic.ComputeCommandEncoder.wait_until_completed",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ديسباتش_ثريدجراوبس": "pymetallic.metallic.ComputeCommandEncoder.dispatch_threadgroups",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ديسباتش_ثريدس": "pymetallic.metallic.ComputeCommandEncoder.dispatch_threads",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_بوفير": "pymetallic.metallic.ComputeCommandEncoder.set_buffer",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_ثريدجراوب_ميموري_طول": "pymetallic.metallic.ComputeCommandEncoder.set_threadgroup_memory_length",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_كومبوت_بيبيلين_حالة": "pymetallic.metallic.ComputeCommandEncoder.set_compute_pipeline_state",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_كوميت": "pymetallic.metallic.ComputeCommandEncoder.commit",
    "بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_نهاية_ينكودينج": "pymetallic.metallic.ComputeCommandEncoder.end_encoding",
    "بيميتاليك_ميتاليك_كيرنيل": "pymetallic.metallic.Kernel",
    "بيميتاليك_ميتاليك_ليبراري": "pymetallic.metallic.Library",
    "بيميتاليك_ميتاليك_ليبراري_ماك_فونكتيون": "pymetallic.metallic.Library.make_function",
    "بيميتاليك_ميتاليك_ميتال_خطأ": "pymetallic.metallic.MetalError",
    "بيميتاليك_هيلبيرس_إيقاف_واتش": "pymetallic.helpers.StopWatch",
    "بيميتاليك_هيلبيرس_انيمات_يت": "pymetallic.helpers.AnimateIt",
    "بيميتاليك_هيلبيرس_انيمات_يت_أضف_فرام": "pymetallic.helpers.AnimateIt.add_frame",
    "بيميتاليك_هيلبيرس_انيمات_يت_ساف": "pymetallic.helpers.AnimateIt.save",
    "بيميتاليك_هيلبيرس_انيمات_يت_شو": "pymetallic.helpers.AnimateIt.show",
    "بيميتاليك_هيلبيرس_انيمات_يت_كولوريز": "pymetallic.helpers.AnimateIt.colorize",
    "بيميتاليك_هيلبيرس_ديسبلي_اري": "pymetallic.helpers.display_array",
    "بيميتاليك_هيلبيرس_شغّل_كومبريهينسيف_يكسامبل": "pymetallic.helpers.run_comprehensive_example",
    "بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس": "pymetallic.helpers.MetalMatrixOperations",
    "بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_جاوسيان_بلور_5_كس_5": "pymetallic.helpers.MetalMatrixOperations.gaussian_blur_5x5",
    "بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_فيكتور_سكال": "pymetallic.helpers.MetalMatrixOperations.vector_scale",
    "بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_فيكتور_وبيراتيونس": "pymetallic.helpers.MetalMatrixOperations.vector_operations",
    "بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_ماتريكس_مولتيبلي": "pymetallic.helpers.MetalMatrixOperations.matrix_multiply",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو": "pymetallic.helpers.MetallicDemo",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_برينت": "pymetallic.helpers.MetallicDemo.print",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_بينتشمارك_فيكتور_وبيراتيونس": "pymetallic.helpers.MetallicDemo.benchmark_vector_operations",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_بينتشمارك_ماتريكس_مولتيبلي": "pymetallic.helpers.MetallicDemo.benchmark_matrix_multiply",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_جلب_ديموس": "pymetallic.helpers.MetallicDemo.get_demos",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ادفانسيد_فيتوريس": "pymetallic.helpers.MetallicDemo.demo_advanced_features",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_باسيك_كومبوت": "pymetallic.helpers.MetallicDemo.demo_basic_compute",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_بيرفورمانك_بينتشمارك": "pymetallic.helpers.MetallicDemo.demo_performance_benchmark",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_خطأ_هاندلينج": "pymetallic.helpers.MetallicDemo.demo_error_handling",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ديفيك_معلومات": "pymetallic.helpers.MetallicDemo.demo_device_info",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_سيلولار_اوتوماتا": "pymetallic.helpers.MetallicDemo.demo_cellular_automata",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_فلويد_ديناميكس": "pymetallic.helpers.MetallicDemo.demo_fluid_dynamics",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ماتريكس_وبيراتيونس": "pymetallic.helpers.MetallicDemo.demo_matrix_operations",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ميموري_باتيرنس": "pymetallic.helpers.MetallicDemo.demo_memory_patterns",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_يماج_بروسيسينج": "pymetallic.helpers.MetallicDemo.demo_image_processing",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_شغّل_كومبليت_ديمو": "pymetallic.helpers.MetallicDemo.run_complete_demo",
    "بيميتاليك_هيلبيرس_ميتاليك_ديمو_ينيتياليز_ميتال": "pymetallic.helpers.MetallicDemo.initialize_metal",
}

PYMETALLIC_CONSTS = {
    "بيميتاليك_كيرنيلس_DEMO_كيرنيلس": "pymetallic.kernels.DEMO_KERNELS",
    "بيميتاليك_كيرنيلس_FLUID_سيمولاتيون_كيرنيلس": "pymetallic.kernels.FLUID_SIMULATION_KERNELS",
    "بيميتاليك_كيرنيلس_GAME_OF_LIFE_كيرنيلس": "pymetallic.kernels.GAME_OF_LIFE_KERNELS",
    "بيميتاليك_كيرنيلس_IMAGE_بروسيسينج_كيرنيلس": "pymetallic.kernels.IMAGE_PROCESSING_KERNELS",
    "بيميتاليك_كيرنيلس_لينالج_كيرنيلس": "pymetallic.kernels.LINALG_KERNELS",
    "بيميتاليك_كيرنيلس_هيلبير_كيرنيلس": "pymetallic.kernels.HELPER_KERNELS",
    "بيميتاليك_ميتاليك_بوفير_ستوراج_بريفات": "pymetallic.metallic.Buffer.STORAGE_PRIVATE",
    "بيميتاليك_ميتاليك_بوفير_ستوراج_شاريد": "pymetallic.metallic.Buffer.STORAGE_SHARED",
    "بيميتاليك_ميتاليك_بوفير_ستوراج_ماناجيد": "pymetallic.metallic.Buffer.STORAGE_MANAGED",
    "بيميتاليك_ميتاليك_ديفيك_ستوراج_شاريد": "pymetallic.metallic.Device.STORAGE_SHARED",
    "بيميتاليك_ميتاليك_هيلبير_كيرنيلس": "pymetallic.metallic.HELPER_KERNELS",
}

IMPORT_MODULES = ['pymetallic', 'pymetallic.helpers', 'pymetallic.kernels', 'pymetallic.metallic', 'pymetallic.scripts.demo', 'pymetallic.scripts.smoke']
IMPORT_CHECK = r"(?<![\w.])(?:pymetallic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMETALLIC_HELP = [
    "# pymetallic - مكتبة pymetallic للغة APL",
]

_PYMETALLIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymetallic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMETALLIC_CONSTS:
        return PYMETALLIC_CONSTS[word]
    if word in PYMETALLIC_FUNCS:
        return PYMETALLIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMETALLIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMETALLIC_TOKEN.sub(_pymetallic_replace, text)
