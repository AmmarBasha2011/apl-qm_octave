Last updated: 2026-12-11

# مكتبة qm_octave للغة APL

مكتبة octave_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `octave_sdk`.

## التثبيت

```
عمار مكتبة تحميل qm_octave
```

أو من داخل مشروعك:

```apl
استورد octave_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `octave_sdk`، فلازم تكون متسطبة:

```
pip install qm-octave
```

## الكلمات اللي بتضيفها

**155 عنصراً عربياً** (الدوال: 151، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكتاف_سدك_باتش_باتش_سينجليتون` | `octave_sdk.batch.BatchSingleton` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_بدء_باتش_نمط` | `octave_sdk.batch.BatchSingleton.start_batch_mode` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_جلب_مخزّن_مودوليس` | `octave_sdk.batch.BatchSingleton.get_cached_modules` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_جلب_مخزّن_وبداتيس` | `octave_sdk.batch.BatchSingleton.get_cached_updates` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ريجيستير_بدء_باتش_رد_نداء` | `octave_sdk.batch.BatchSingleton.register_start_batch_callback` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ريجيستير_نهاية_باتش_رد_نداء` | `octave_sdk.batch.BatchSingleton.register_end_batch_callback` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ضبط_مخزّن_مودوليس` | `octave_sdk.batch.BatchSingleton.set_cached_modules` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ضبط_مخزّن_وبداتيس` | `octave_sdk.batch.BatchSingleton.set_cached_updates` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_نهاية_باتش_نمط` | `octave_sdk.batch.BatchSingleton.end_batch_mode` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ونريجيستير_بدء_باتش_رد_نداء` | `octave_sdk.batch.BatchSingleton.unregister_start_batch_callback` | دالة |
| `وكتاف_سدك_باتش_باتش_سينجليتون_ونريجيستير_نهاية_باتش_رد_نداء` | `octave_sdk.batch.BatchSingleton.unregister_end_batch_callback` | دالة |
| `وكتاف_سدك_باتش_باتشيد` | `octave_sdk.batch.Batched` | دالة |
| `وكتاف_سدك_سينجليتون_سينجليتون` | `octave_sdk.singleton.Singleton` | دالة |
| `وكتاف_سدك_سينجليتون_سينجليتون_احذف_ينستانسيس_فور_نوع` | `octave_sdk.singleton.Singleton.delete_instances_for_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_سينث_كونفليكتس` | `octave_sdk.conflict_manager.SynthConflicts` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_سينث_كونفليكتس_برينت_خطأ` | `octave_sdk.conflict_manager.SynthConflicts.print_error` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت` | `octave_sdk.conflict_manager.CouplingConflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_جلب_استثناء_نوع` | `octave_sdk.conflict_manager.CouplingConflict.get_exception_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_جلب_هل_كونفليكت` | `octave_sdk.conflict_manager.CouplingConflict.get_is_conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_هل_موست_ريس_خطأ` | `octave_sdk.conflict_manager.CouplingConflict.is_must_raise_error` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كونفليكت` | `octave_sdk.conflict_manager.Conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_جلب_استثناء_نوع` | `octave_sdk.conflict_manager.Conflict.get_exception_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_جلب_هل_كونفليكت` | `octave_sdk.conflict_manager.Conflict.get_is_conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_هل_موست_ريس_خطأ` | `octave_sdk.conflict_manager.Conflict.is_must_raise_error` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت` | `octave_sdk.conflict_manager.LoopbackInternalShareConflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_جلب_استثناء_نوع` | `octave_sdk.conflict_manager.LoopbackInternalShareConflict.get_exception_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_جلب_هل_كونفليكت` | `octave_sdk.conflict_manager.LoopbackInternalShareConflict.get_is_conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_هل_موست_ريس_خطأ` | `octave_sdk.conflict_manager.LoopbackInternalShareConflict.is_must_raise_error` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت` | `octave_sdk.conflict_manager.InternalShareConflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_جلب_استثناء_نوع` | `octave_sdk.conflict_manager.InternalShareConflict.get_exception_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_جلب_هل_كونفليكت` | `octave_sdk.conflict_manager.InternalShareConflict.get_is_conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_هل_موست_ريس_خطأ` | `octave_sdk.conflict_manager.InternalShareConflict.is_must_raise_error` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت` | `octave_sdk.conflict_manager.InternalExternalOverrideConflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_جلب_استثناء_نوع` | `octave_sdk.conflict_manager.InternalExternalOverrideConflict.get_exception_type` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_جلب_هل_كونفليكت` | `octave_sdk.conflict_manager.InternalExternalOverrideConflict.get_is_conflict` | دالة |
| `وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_هل_موست_ريس_خطأ` | `octave_sdk.conflict_manager.InternalExternalOverrideConflict.is_must_raise_error` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_قم_وكتاف_استثناء` | `octave_sdk.conflict_exceptions.QmOctaveException` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_كاوبلينج_كونفليكت_استثناء` | `octave_sdk.conflict_exceptions.CouplingConflictException` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_كونفليكت_استثناء` | `octave_sdk.conflict_exceptions.ConflictException` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_لوباك_ينتيرنال_شار_كونفليكت_استثناء` | `octave_sdk.conflict_exceptions.LoopbackInternalShareConflictException` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_ينتيرنال_شار_كونفليكت_استثناء` | `octave_sdk.conflict_exceptions.InternalShareConflictException` | دالة |
| `وكتاف_سدك_كونفليكت_يكسيبتيونس_ينتيرنال_يكستيرنال_وفيريد_استثناء` | `octave_sdk.conflict_exceptions.InternalExternalOverrideException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_RF_ينبوت_LO_ساورك` | `octave_sdk.connectivity.connectivity.RFInputLOSource` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_اوتبوت_ديفيك_معلومات` | `octave_sdk.connectivity.connectivity.SynthOutputDeviceInfo` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_بانيل_مابينج` | `octave_sdk.connectivity.connectivity.SynthPanelMapping` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_مابينج` | `octave_sdk.connectivity.connectivity.SynthMapping` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_ينبوت_مابينج` | `octave_sdk.connectivity.connectivity.SynthInputMapping` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_صفّي_فيلتيريد_وركينج_مودوليس` | `octave_sdk.connectivity.connectivity_filter.FilteredWorkingModules` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_رف_ين_لو_حسب_رف_اوت` | `octave_sdk.connectivity.connectivity.convert_rf_in_lo_by_rf_out` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_رف_ين_ينوم_إلى_وكتاف_لو_ينبوت` | `octave_sdk.connectivity.connectivity.convert_rf_in_enum_to_octave_lo_input` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_وكتاف_لو_ينبوت_ينوم_إلى_رف_ين` | `octave_sdk.connectivity.connectivity.convert_octave_lo_input_enum_to_rf_in` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي` | `octave_sdk.connectivity.connectivity.Connectivity` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_رف_ساورك_من_رف_ينبوت` | `octave_sdk.connectivity.connectivity.Connectivity.get_rf_source_of_rf_input` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_رف_وب_دون_حسب_سينث_اوتبوت` | `octave_sdk.connectivity.connectivity.Connectivity.get_rf_up_down_by_synth_output` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_فروم_اوتبوت_بورت` | `octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_from_output_port` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_من_رف_اوت_لو` | `octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_of_rf_out_lo` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_من_رف_ين_لو` | `octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_of_rf_in_lo` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_حسب_سينث_اوتبوت` | `octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_by_synth_output` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_اوتبوت` | `octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_output` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_ينبوت_أول` | `octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_input_first` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_ينبوت_ثانية` | `octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_input_second` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_يف_حسب_دون_كونف` | `octave_sdk.connectivity.connectivity.Connectivity.get_if_by_down_conv` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_يق_تشانيلس_فور_رف_اوتبوت` | `octave_sdk.connectivity.connectivity.Connectivity.get_iq_channels_for_rf_output` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_اوت_حسب_سينث` | `octave_sdk.connectivity.connectivity.Connectivity.rf_out_by_synth` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_اوتبوتس_ينديسيس` | `octave_sdk.connectivity.connectivity.Connectivity.rf_outputs_indices` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_ينبوتس_ينديسيس` | `octave_sdk.connectivity.connectivity.Connectivity.rf_inputs_indices` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_رف_اوت` | `octave_sdk.connectivity.connectivity.Connectivity.synth_by_rf_out` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_رف_ين` | `octave_sdk.connectivity.connectivity.Connectivity.synth_by_rf_in` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_لو_ساورك` | `octave_sdk.connectivity.connectivity.Connectivity.synth_by_lo_source` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_ينديسيس` | `octave_sdk.connectivity.connectivity.Connectivity.synth_indices` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_مودوليس_سلوتس_فروم_يدينتيتي` | `octave_sdk.connectivity.connectivity.ModulesSlotsFromIdentity` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وب_ور_دون_يد` | `octave_sdk.connectivity.connectivity.UpOrDownId` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_RF_ينبوت_RF_ساورك` | `octave_sdk.connectivity.connectivity_util.RFInputRFSource` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_رفساورك_سينث_اوتبوت_ونيوف` | `octave_sdk.connectivity.connectivity_util_private.clear_rfsource_synth_output_oneof` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_رفساورك_وب_كونف_ونيوف` | `octave_sdk.connectivity.connectivity_util_private.clear_rfsource_up_conv_oneof` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_يفساورك_دون_كونف_ونيوف` | `octave_sdk.connectivity.connectivity_util_private.clear_ifsource_down_conv_oneof` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_اسم` | `octave_sdk.connectivity.connectivity_util_private.get_rf_source_name` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_فروم_سينث_بانيل_اوتبوت` | `octave_sdk.connectivity.connectivity_util_private.get_rf_source_from_synth_panel_output` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_نوع` | `octave_sdk.connectivity.connectivity_util_private.get_rf_source_type` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_يف_ساورك_نوع` | `octave_sdk.connectivity.connectivity_util_private.get_if_source_type` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_رف_ساورك_نوع` | `octave_sdk.connectivity.connectivity_util_private.RfSourceType` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_فاليدات_رف_ساورك_نوع` | `octave_sdk.connectivity.connectivity_util_private.validate_rf_source_type` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_يف_ساورك_نوع` | `octave_sdk.connectivity.connectivity_util_private.IfSourceType` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_سلوت_فهرس_إلى_بانيل_مابينج` | `octave_sdk.connectivity.connectivity_util.slot_index_to_panel_mapping` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وكتاف_LO_ساورك` | `octave_sdk.connectivity.connectivity.OctaveLOSource` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وكتاف_اوتبوت` | `octave_sdk.connectivity.connectivity.OctaveOutput` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_رف_ساورك_نوع_استثناء` | `octave_sdk.connectivity.exceptions.RfSourceTypeException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_كونيكتيفيتي_استثناء` | `octave_sdk.connectivity.exceptions.ConnectivityException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_لو_ساورك_قيمة_استثناء` | `octave_sdk.connectivity.exceptions.LoSourceValueException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_لوباك_إعداد_استثناء` | `octave_sdk.connectivity.exceptions.LoopbackConfigException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_يكسبلور_ريسبونس_استثناء` | `octave_sdk.connectivity.exceptions.ExploreResponseException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_يكستيرنال_ينبوت_نوع_استثناء` | `octave_sdk.connectivity.exceptions.ExternalInputTypeException` | دالة |
| `وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_ينفاليد_يدينتيتي_استثناء` | `octave_sdk.connectivity.exceptions.InvalidIdentityException` | دالة |
| `وكتاف_سدك_هيلث_كلينت_هيلث_كلينت` | `octave_sdk.health_client.HealthClient` | دالة |
| `وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_إيقاف` | `octave_sdk.health_client.HealthClient.stop` | دالة |
| `وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_بدء` | `octave_sdk.health_client.HealthClient.start` | دالة |
| `وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_شغّل_ونك` | `octave_sdk.health_client.HealthClient.run_once` | دالة |
| `وكتاف_سدك_هيلث_مونيتور_هيلث_مونيتور` | `octave_sdk.health_monitor.HealthMonitor` | دالة |
| `وكتاف_سدك_هيلث_مونيتور_هيلث_مونيتور_شغّل_ونك` | `octave_sdk.health_monitor.HealthMonitor.run_once` | دالة |
| `وكتاف_سدك_وكتاف_IF_نمط` | `octave_sdk.octave.IFMode` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت` | `octave_sdk.octave.RFOutput` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_اوتبوت` | `octave_sdk.octave.RFOutput.get_output` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_تيمبيراتور` | `octave_sdk.octave.RFOutput.get_temperature` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_جين` | `octave_sdk.octave.RFOutput.get_gain` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_ساورسيس` | `octave_sdk.octave.RFOutput.get_lo_sources` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_ساورك` | `octave_sdk.octave.RFOutput.get_lo_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_فريكوينسي` | `octave_sdk.octave.RFOutput.get_lo_frequency` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_يق_تشانيلس` | `octave_sdk.octave.RFOutput.get_iq_channels` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_اوتبوت` | `octave_sdk.octave.RFOutput.set_output` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_جين` | `octave_sdk.octave.RFOutput.set_gain` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_لو_ساورك` | `octave_sdk.octave.RFOutput.set_lo_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_لو_فريكوينسي` | `octave_sdk.octave.RFOutput.set_lo_frequency` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_لو_ساورك_خيار` | `octave_sdk.octave.RFOutputLoSourceOption` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوت_نمط` | `octave_sdk.octave.RFOutputMode` | دالة |
| `وكتاف_سدك_وكتاف_RF_اوتبوتس` | `octave_sdk.octave.RFOutputs` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت` | `octave_sdk.octave.RFInput` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_تيمبيراتور` | `octave_sdk.octave.RFInput.get_temperature` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_رف_ساورك` | `octave_sdk.octave.RFInput.get_rf_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_ساورسيس` | `octave_sdk.octave.RFInput.get_lo_sources` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_ساورك` | `octave_sdk.octave.RFInput.get_lo_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_فريكوينسي` | `octave_sdk.octave.RFInput.get_lo_frequency` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_يف_نمط_ق` | `octave_sdk.octave.RFInput.get_if_mode_q` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_جلب_يف_نمط_ي` | `octave_sdk.octave.RFInput.get_if_mode_i` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_رف_ساورك` | `octave_sdk.octave.RFInput.set_rf_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_لو_ساورك` | `octave_sdk.octave.RFInput.set_lo_source` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_لو_فريكوينسي` | `octave_sdk.octave.RFInput.set_lo_frequency` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_يف_نمط_ق` | `octave_sdk.octave.RFInput.set_if_mode_q` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_يف_نمط_ي` | `octave_sdk.octave.RFInput.set_if_mode_i` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوت_لو_ساورك_خيار` | `octave_sdk.octave.RFInputLoSourceOption` | دالة |
| `وكتاف_سدك_وكتاف_RF_ينبوتس` | `octave_sdk.octave.RFInputs` | دالة |
| `وكتاف_سدك_وكتاف_اسينك_ثريد_كونيكتيون_ديتيلس` | `octave_sdk.octave_async_thread.ConnectionDetails` | دالة |
| `وكتاف_سدك_وكتاف_اسينك_ثريد_يفينت_لوب_ثريد` | `octave_sdk.octave_async_thread.EventLoopThread` | دالة |
| `وكتاف_سدك_وكتاف_اسينك_ثريد_يفينت_لوب_ثريد_إيقاف` | `octave_sdk.octave_async_thread.EventLoopThread.stop` | دالة |
| `وكتاف_سدك_وكتاف_كلوك_فريكوينسي` | `octave_sdk.octave.ClockFrequency` | دالة |
| `وكتاف_سدك_وكتاف_كلوك_معلومات` | `octave_sdk.octave.ClockInfo` | دالة |
| `وكتاف_سدك_وكتاف_كلوك_نوع` | `octave_sdk.octave.ClockType` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف` | `octave_sdk.octave.Octave` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_بدء_باتش_نمط` | `octave_sdk.octave.Octave.start_batch_mode` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_بيرفورم_هيلثتشيك` | `octave_sdk.octave.Octave.perform_healthcheck` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_جلب_ديتيلس` | `octave_sdk.octave.Octave.get_details` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_جلب_فيرسيون` | `octave_sdk.octave.Octave.get_version` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_جلب_كلوك` | `octave_sdk.octave.Octave.get_clock` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ديتيلس` | `octave_sdk.octave.OctaveDetails` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ريستور_افتراضي_حالة` | `octave_sdk.octave.Octave.restore_default_state` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ريستور_حالة` | `octave_sdk.octave.Octave.restore_state` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ريسيت` | `octave_sdk.octave.Octave.reset` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ساف_افتراضي_حالة` | `octave_sdk.octave.Octave.save_default_state` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_سنابشوت_حالة` | `octave_sdk.octave.Octave.snapshot_state` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_ضبط_كلوك` | `octave_sdk.octave.Octave.set_clock` | دالة |
| `وكتاف_سدك_وكتاف_وكتاف_نهاية_باتش_نمط` | `octave_sdk.octave.Octave.end_batch_mode` | دالة |
| `وكتاف_سدك_وكتاف_ونابل_إلى_ضبط_فريكوينسي_خطأ` | `octave_sdk.octave.UnableToSetFrequencyError` | دالة |
| `وكتاف_سدك_هيلث_كلينت_NUM_كونيكتيون_ريتريس` | `octave_sdk.health_client.NUM_CONNECTION_RETRIES` | ثابت |
| `وكتاف_سدك_وكتاف_اسينك_ثريد_BASE_مهلة` | `octave_sdk.octave_async_thread.BASE_TIMEOUT` | ثابت |
| `وكتاف_سدك_وكتاف_اسينك_ثريد_MAX_ميساج_SIZE` | `octave_sdk.octave_async_thread.MAX_MESSAGE_SIZE` | ثابت |
| `وكتاف_سدك_وكتاف_افتراضي_STATE` | `octave_sdk.octave.DEFAULT_STATE` | ثابت |
