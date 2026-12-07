# مكتبة pymetallic للغة APL

مكتبة pymetallic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymetallic`.

## التثبيت

```
عمار مكتبة تحميل pymetallic
```

أو من داخل مشروعك:

```apl
استورد pymetallic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymetallic`، فلازم تكون متسطبة:

```
pip install pymetallic
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 81، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيميتاليك_جلب_افتراضي_ديفيك` | `pymetallic.get_default_device` | دالة |
| `بيميتاليك_سكريبتس_ديمو_مين` | `pymetallic.scripts.demo.main` | دالة |
| `بيميتاليك_سكريبتس_سموك_مين` | `pymetallic.scripts.smoke.main` | دالة |
| `بيميتاليك_كيرنيلس_جلب_كيرنيل_ساورك` | `pymetallic.kernels.get_kernel_source` | دالة |
| `بيميتاليك_ميتاليك_اسينك_بوفير_فروم_نومبي` | `pymetallic.metallic.async_buffer_from_numpy` | دالة |
| `بيميتاليك_ميتاليك_اقرأ_سكالار` | `pymetallic.metallic.read_scalar` | دالة |
| `بيميتاليك_ميتاليك_بليت_كوماند_ينكودير` | `pymetallic.metallic.BlitCommandEncoder` | دالة |
| `بيميتاليك_ميتاليك_بليت_كوماند_ينكودير_انسخ_فروم_بوفير` | `pymetallic.metallic.BlitCommandEncoder.copy_from_buffer` | دالة |
| `بيميتاليك_ميتاليك_بليت_كوماند_ينكودير_نهاية_ينكودينج` | `pymetallic.metallic.BlitCommandEncoder.end_encoding` | دالة |
| `بيميتاليك_ميتاليك_بوفير` | `pymetallic.metallic.Buffer` | دالة |
| `بيميتاليك_ميتاليك_بوفير_إلى_نومبي` | `pymetallic.metallic.Buffer.to_numpy` | دالة |
| `بيميتاليك_ميتاليك_بوفير_فروم_نومبي` | `pymetallic.metallic.Buffer.from_numpy` | دالة |
| `بيميتاليك_ميتاليك_ديفيك` | `pymetallic.metallic.Device` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_اقرأ_سكالار` | `pymetallic.metallic.Device.read_scalar` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_جلب_افتراضي_ديفيك` | `pymetallic.metallic.Device.get_default_device` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_جلب_كل_ديفيسيس` | `pymetallic.metallic.Device.get_all_devices` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_سوبورتس_شادير_باريسينتريك_كورديناتيس` | `pymetallic.metallic.Device.supports_shader_barycentric_coordinates` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_بوفير` | `pymetallic.metallic.Device.make_buffer` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_بوفير_فروم_نومبي` | `pymetallic.metallic.Device.make_buffer_from_numpy` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_كوماند_كويوي` | `pymetallic.metallic.Device.make_command_queue` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_كومبوت_بيبيلين_حالة` | `pymetallic.metallic.Device.make_compute_pipeline_state` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_كيرنيل` | `pymetallic.metallic.Device.make_kernel` | دالة |
| `بيميتاليك_ميتاليك_ديفيك_ماك_ليبراري` | `pymetallic.metallic.Device.make_library` | دالة |
| `بيميتاليك_ميتاليك_سكالار_أضف` | `pymetallic.metallic.scalar_add` | دالة |
| `بيميتاليك_ميتاليك_سكالار_مولتيبلي` | `pymetallic.metallic.scalar_multiply` | دالة |
| `بيميتاليك_ميتاليك_شغّل_سيمبل_كومبوت_يكسامبل` | `pymetallic.metallic.run_simple_compute_example` | دالة |
| `بيميتاليك_ميتاليك_فونكتيون` | `pymetallic.metallic.Function` | دالة |
| `بيميتاليك_ميتاليك_فيل_و_32` | `pymetallic.metallic.fill_u32` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير` | `pymetallic.metallic.CommandBuffer` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_انتظار_ونتيل_كومبليتيد` | `pymetallic.metallic.CommandBuffer.wait_until_completed` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_جلب_ستاتوس` | `pymetallic.metallic.CommandBuffer.get_status` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_كومبوت_كوماند_ينكودير` | `pymetallic.metallic.CommandBuffer.compute_command_encoder` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_كوميت` | `pymetallic.metallic.CommandBuffer.commit` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_ماك_بليت_كوماند_ينكودير` | `pymetallic.metallic.CommandBuffer.make_blit_command_encoder` | دالة |
| `بيميتاليك_ميتاليك_كوماند_بوفير_ماك_كومبوت_كوماند_ينكودير` | `pymetallic.metallic.CommandBuffer.make_compute_command_encoder` | دالة |
| `بيميتاليك_ميتاليك_كوماند_كويوي` | `pymetallic.metallic.CommandQueue` | دالة |
| `بيميتاليك_ميتاليك_كوماند_كويوي_ماك_كوماند_بوفير` | `pymetallic.metallic.CommandQueue.make_command_buffer` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_بيبيلين_حالة` | `pymetallic.metallic.ComputePipelineState` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير` | `pymetallic.metallic.ComputeCommandEncoder` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_انتظار_ونتيل_كومبليتيد` | `pymetallic.metallic.ComputeCommandEncoder.wait_until_completed` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ديسباتش_ثريدجراوبس` | `pymetallic.metallic.ComputeCommandEncoder.dispatch_threadgroups` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ديسباتش_ثريدس` | `pymetallic.metallic.ComputeCommandEncoder.dispatch_threads` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_بوفير` | `pymetallic.metallic.ComputeCommandEncoder.set_buffer` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_ثريدجراوب_ميموري_طول` | `pymetallic.metallic.ComputeCommandEncoder.set_threadgroup_memory_length` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_ضبط_كومبوت_بيبيلين_حالة` | `pymetallic.metallic.ComputeCommandEncoder.set_compute_pipeline_state` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_كوميت` | `pymetallic.metallic.ComputeCommandEncoder.commit` | دالة |
| `بيميتاليك_ميتاليك_كومبوت_كوماند_ينكودير_نهاية_ينكودينج` | `pymetallic.metallic.ComputeCommandEncoder.end_encoding` | دالة |
| `بيميتاليك_ميتاليك_كيرنيل` | `pymetallic.metallic.Kernel` | دالة |
| `بيميتاليك_ميتاليك_ليبراري` | `pymetallic.metallic.Library` | دالة |
| `بيميتاليك_ميتاليك_ليبراري_ماك_فونكتيون` | `pymetallic.metallic.Library.make_function` | دالة |
| `بيميتاليك_ميتاليك_ميتال_خطأ` | `pymetallic.metallic.MetalError` | دالة |
| `بيميتاليك_هيلبيرس_إيقاف_واتش` | `pymetallic.helpers.StopWatch` | دالة |
| `بيميتاليك_هيلبيرس_انيمات_يت` | `pymetallic.helpers.AnimateIt` | دالة |
| `بيميتاليك_هيلبيرس_انيمات_يت_أضف_فرام` | `pymetallic.helpers.AnimateIt.add_frame` | دالة |
| `بيميتاليك_هيلبيرس_انيمات_يت_ساف` | `pymetallic.helpers.AnimateIt.save` | دالة |
| `بيميتاليك_هيلبيرس_انيمات_يت_شو` | `pymetallic.helpers.AnimateIt.show` | دالة |
| `بيميتاليك_هيلبيرس_انيمات_يت_كولوريز` | `pymetallic.helpers.AnimateIt.colorize` | دالة |
| `بيميتاليك_هيلبيرس_ديسبلي_اري` | `pymetallic.helpers.display_array` | دالة |
| `بيميتاليك_هيلبيرس_شغّل_كومبريهينسيف_يكسامبل` | `pymetallic.helpers.run_comprehensive_example` | دالة |
| `بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس` | `pymetallic.helpers.MetalMatrixOperations` | دالة |
| `بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_جاوسيان_بلور_5_كس_5` | `pymetallic.helpers.MetalMatrixOperations.gaussian_blur_5x5` | دالة |
| `بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_فيكتور_سكال` | `pymetallic.helpers.MetalMatrixOperations.vector_scale` | دالة |
| `بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_فيكتور_وبيراتيونس` | `pymetallic.helpers.MetalMatrixOperations.vector_operations` | دالة |
| `بيميتاليك_هيلبيرس_ميتال_ماتريكس_وبيراتيونس_ماتريكس_مولتيبلي` | `pymetallic.helpers.MetalMatrixOperations.matrix_multiply` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو` | `pymetallic.helpers.MetallicDemo` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_برينت` | `pymetallic.helpers.MetallicDemo.print` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_بينتشمارك_فيكتور_وبيراتيونس` | `pymetallic.helpers.MetallicDemo.benchmark_vector_operations` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_بينتشمارك_ماتريكس_مولتيبلي` | `pymetallic.helpers.MetallicDemo.benchmark_matrix_multiply` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_جلب_ديموس` | `pymetallic.helpers.MetallicDemo.get_demos` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ادفانسيد_فيتوريس` | `pymetallic.helpers.MetallicDemo.demo_advanced_features` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_باسيك_كومبوت` | `pymetallic.helpers.MetallicDemo.demo_basic_compute` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_بيرفورمانك_بينتشمارك` | `pymetallic.helpers.MetallicDemo.demo_performance_benchmark` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_خطأ_هاندلينج` | `pymetallic.helpers.MetallicDemo.demo_error_handling` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ديفيك_معلومات` | `pymetallic.helpers.MetallicDemo.demo_device_info` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_سيلولار_اوتوماتا` | `pymetallic.helpers.MetallicDemo.demo_cellular_automata` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_فلويد_ديناميكس` | `pymetallic.helpers.MetallicDemo.demo_fluid_dynamics` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ماتريكس_وبيراتيونس` | `pymetallic.helpers.MetallicDemo.demo_matrix_operations` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_ميموري_باتيرنس` | `pymetallic.helpers.MetallicDemo.demo_memory_patterns` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ديمو_يماج_بروسيسينج` | `pymetallic.helpers.MetallicDemo.demo_image_processing` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_شغّل_كومبليت_ديمو` | `pymetallic.helpers.MetallicDemo.run_complete_demo` | دالة |
| `بيميتاليك_هيلبيرس_ميتاليك_ديمو_ينيتياليز_ميتال` | `pymetallic.helpers.MetallicDemo.initialize_metal` | دالة |
| `بيميتاليك_كيرنيلس_DEMO_كيرنيلس` | `pymetallic.kernels.DEMO_KERNELS` | ثابت |
| `بيميتاليك_كيرنيلس_FLUID_سيمولاتيون_كيرنيلس` | `pymetallic.kernels.FLUID_SIMULATION_KERNELS` | ثابت |
| `بيميتاليك_كيرنيلس_GAME_OF_LIFE_كيرنيلس` | `pymetallic.kernels.GAME_OF_LIFE_KERNELS` | ثابت |
| `بيميتاليك_كيرنيلس_IMAGE_بروسيسينج_كيرنيلس` | `pymetallic.kernels.IMAGE_PROCESSING_KERNELS` | ثابت |
| `بيميتاليك_كيرنيلس_لينالج_كيرنيلس` | `pymetallic.kernels.LINALG_KERNELS` | ثابت |
| `بيميتاليك_كيرنيلس_هيلبير_كيرنيلس` | `pymetallic.kernels.HELPER_KERNELS` | ثابت |
| `بيميتاليك_ميتاليك_بوفير_ستوراج_بريفات` | `pymetallic.metallic.Buffer.STORAGE_PRIVATE` | ثابت |
| `بيميتاليك_ميتاليك_بوفير_ستوراج_شاريد` | `pymetallic.metallic.Buffer.STORAGE_SHARED` | ثابت |
| `بيميتاليك_ميتاليك_بوفير_ستوراج_ماناجيد` | `pymetallic.metallic.Buffer.STORAGE_MANAGED` | ثابت |
| `بيميتاليك_ميتاليك_ديفيك_ستوراج_شاريد` | `pymetallic.metallic.Device.STORAGE_SHARED` | ثابت |
| `بيميتاليك_ميتاليك_هيلبير_كيرنيلس` | `pymetallic.metallic.HELPER_KERNELS` | ثابت |
