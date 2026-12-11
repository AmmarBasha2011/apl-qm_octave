"""مولّد تلقائياً — مكتبة qm_octave لـ APL.

مكتبة octave_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية octave_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QM_OCTAVE_FUNCS = {
    "وكتاف_سدك_باتش_باتش_سينجليتون": "octave_sdk.batch.BatchSingleton",
    "وكتاف_سدك_باتش_باتش_سينجليتون_بدء_باتش_نمط": "octave_sdk.batch.BatchSingleton.start_batch_mode",
    "وكتاف_سدك_باتش_باتش_سينجليتون_جلب_مخزّن_مودوليس": "octave_sdk.batch.BatchSingleton.get_cached_modules",
    "وكتاف_سدك_باتش_باتش_سينجليتون_جلب_مخزّن_وبداتيس": "octave_sdk.batch.BatchSingleton.get_cached_updates",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ريجيستير_بدء_باتش_رد_نداء": "octave_sdk.batch.BatchSingleton.register_start_batch_callback",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ريجيستير_نهاية_باتش_رد_نداء": "octave_sdk.batch.BatchSingleton.register_end_batch_callback",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ضبط_مخزّن_مودوليس": "octave_sdk.batch.BatchSingleton.set_cached_modules",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ضبط_مخزّن_وبداتيس": "octave_sdk.batch.BatchSingleton.set_cached_updates",
    "وكتاف_سدك_باتش_باتش_سينجليتون_نهاية_باتش_نمط": "octave_sdk.batch.BatchSingleton.end_batch_mode",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ونريجيستير_بدء_باتش_رد_نداء": "octave_sdk.batch.BatchSingleton.unregister_start_batch_callback",
    "وكتاف_سدك_باتش_باتش_سينجليتون_ونريجيستير_نهاية_باتش_رد_نداء": "octave_sdk.batch.BatchSingleton.unregister_end_batch_callback",
    "وكتاف_سدك_باتش_باتشيد": "octave_sdk.batch.Batched",
    "وكتاف_سدك_سينجليتون_سينجليتون": "octave_sdk.singleton.Singleton",
    "وكتاف_سدك_سينجليتون_سينجليتون_احذف_ينستانسيس_فور_نوع": "octave_sdk.singleton.Singleton.delete_instances_for_type",
    "وكتاف_سدك_كونفليكت_ماناجير_سينث_كونفليكتس": "octave_sdk.conflict_manager.SynthConflicts",
    "وكتاف_سدك_كونفليكت_ماناجير_سينث_كونفليكتس_برينت_خطأ": "octave_sdk.conflict_manager.SynthConflicts.print_error",
    "وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت": "octave_sdk.conflict_manager.CouplingConflict",
    "وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_جلب_استثناء_نوع": "octave_sdk.conflict_manager.CouplingConflict.get_exception_type",
    "وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_جلب_هل_كونفليكت": "octave_sdk.conflict_manager.CouplingConflict.get_is_conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_كاوبلينج_كونفليكت_هل_موست_ريس_خطأ": "octave_sdk.conflict_manager.CouplingConflict.is_must_raise_error",
    "وكتاف_سدك_كونفليكت_ماناجير_كونفليكت": "octave_sdk.conflict_manager.Conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_جلب_استثناء_نوع": "octave_sdk.conflict_manager.Conflict.get_exception_type",
    "وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_جلب_هل_كونفليكت": "octave_sdk.conflict_manager.Conflict.get_is_conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_كونفليكت_هل_موست_ريس_خطأ": "octave_sdk.conflict_manager.Conflict.is_must_raise_error",
    "وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت": "octave_sdk.conflict_manager.LoopbackInternalShareConflict",
    "وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_جلب_استثناء_نوع": "octave_sdk.conflict_manager.LoopbackInternalShareConflict.get_exception_type",
    "وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_جلب_هل_كونفليكت": "octave_sdk.conflict_manager.LoopbackInternalShareConflict.get_is_conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_لوباك_ينتيرنال_شار_كونفليكت_هل_موست_ريس_خطأ": "octave_sdk.conflict_manager.LoopbackInternalShareConflict.is_must_raise_error",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت": "octave_sdk.conflict_manager.InternalShareConflict",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_جلب_استثناء_نوع": "octave_sdk.conflict_manager.InternalShareConflict.get_exception_type",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_جلب_هل_كونفليكت": "octave_sdk.conflict_manager.InternalShareConflict.get_is_conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_شار_كونفليكت_هل_موست_ريس_خطأ": "octave_sdk.conflict_manager.InternalShareConflict.is_must_raise_error",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت": "octave_sdk.conflict_manager.InternalExternalOverrideConflict",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_جلب_استثناء_نوع": "octave_sdk.conflict_manager.InternalExternalOverrideConflict.get_exception_type",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_جلب_هل_كونفليكت": "octave_sdk.conflict_manager.InternalExternalOverrideConflict.get_is_conflict",
    "وكتاف_سدك_كونفليكت_ماناجير_ينتيرنال_يكستيرنال_وفيريد_كونفليكت_هل_موست_ريس_خطأ": "octave_sdk.conflict_manager.InternalExternalOverrideConflict.is_must_raise_error",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_قم_وكتاف_استثناء": "octave_sdk.conflict_exceptions.QmOctaveException",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_كاوبلينج_كونفليكت_استثناء": "octave_sdk.conflict_exceptions.CouplingConflictException",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_كونفليكت_استثناء": "octave_sdk.conflict_exceptions.ConflictException",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_لوباك_ينتيرنال_شار_كونفليكت_استثناء": "octave_sdk.conflict_exceptions.LoopbackInternalShareConflictException",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_ينتيرنال_شار_كونفليكت_استثناء": "octave_sdk.conflict_exceptions.InternalShareConflictException",
    "وكتاف_سدك_كونفليكت_يكسيبتيونس_ينتيرنال_يكستيرنال_وفيريد_استثناء": "octave_sdk.conflict_exceptions.InternalExternalOverrideException",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_RF_ينبوت_LO_ساورك": "octave_sdk.connectivity.connectivity.RFInputLOSource",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_اوتبوت_ديفيك_معلومات": "octave_sdk.connectivity.connectivity.SynthOutputDeviceInfo",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_بانيل_مابينج": "octave_sdk.connectivity.connectivity.SynthPanelMapping",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_مابينج": "octave_sdk.connectivity.connectivity.SynthMapping",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_سينث_ينبوت_مابينج": "octave_sdk.connectivity.connectivity.SynthInputMapping",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_صفّي_فيلتيريد_وركينج_مودوليس": "octave_sdk.connectivity.connectivity_filter.FilteredWorkingModules",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_رف_ين_لو_حسب_رف_اوت": "octave_sdk.connectivity.connectivity.convert_rf_in_lo_by_rf_out",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_رف_ين_ينوم_إلى_وكتاف_لو_ينبوت": "octave_sdk.connectivity.connectivity.convert_rf_in_enum_to_octave_lo_input",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونفيرت_وكتاف_لو_ينبوت_ينوم_إلى_رف_ين": "octave_sdk.connectivity.connectivity.convert_octave_lo_input_enum_to_rf_in",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي": "octave_sdk.connectivity.connectivity.Connectivity",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_رف_ساورك_من_رف_ينبوت": "octave_sdk.connectivity.connectivity.Connectivity.get_rf_source_of_rf_input",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_رف_وب_دون_حسب_سينث_اوتبوت": "octave_sdk.connectivity.connectivity.Connectivity.get_rf_up_down_by_synth_output",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_فروم_اوتبوت_بورت": "octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_from_output_port",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_من_رف_اوت_لو": "octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_of_rf_out_lo",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_سينث_فهرس_من_رف_ين_لو": "octave_sdk.connectivity.connectivity.Connectivity.get_synth_index_of_rf_in_lo",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_حسب_سينث_اوتبوت": "octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_by_synth_output",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_اوتبوت": "octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_output",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_ينبوت_أول": "octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_input_first",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_لو_ساورك_من_رف_ينبوت_ثانية": "octave_sdk.connectivity.connectivity.Connectivity.get_lo_source_of_rf_input_second",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_يف_حسب_دون_كونف": "octave_sdk.connectivity.connectivity.Connectivity.get_if_by_down_conv",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_جلب_يق_تشانيلس_فور_رف_اوتبوت": "octave_sdk.connectivity.connectivity.Connectivity.get_iq_channels_for_rf_output",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_اوت_حسب_سينث": "octave_sdk.connectivity.connectivity.Connectivity.rf_out_by_synth",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_اوتبوتس_ينديسيس": "octave_sdk.connectivity.connectivity.Connectivity.rf_outputs_indices",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_رف_ينبوتس_ينديسيس": "octave_sdk.connectivity.connectivity.Connectivity.rf_inputs_indices",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_رف_اوت": "octave_sdk.connectivity.connectivity.Connectivity.synth_by_rf_out",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_رف_ين": "octave_sdk.connectivity.connectivity.Connectivity.synth_by_rf_in",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_حسب_لو_ساورك": "octave_sdk.connectivity.connectivity.Connectivity.synth_by_lo_source",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_كونيكتيفيتي_سينث_ينديسيس": "octave_sdk.connectivity.connectivity.Connectivity.synth_indices",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_مودوليس_سلوتس_فروم_يدينتيتي": "octave_sdk.connectivity.connectivity.ModulesSlotsFromIdentity",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وب_ور_دون_يد": "octave_sdk.connectivity.connectivity.UpOrDownId",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_RF_ينبوت_RF_ساورك": "octave_sdk.connectivity.connectivity_util.RFInputRFSource",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_رفساورك_سينث_اوتبوت_ونيوف": "octave_sdk.connectivity.connectivity_util_private.clear_rfsource_synth_output_oneof",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_رفساورك_وب_كونف_ونيوف": "octave_sdk.connectivity.connectivity_util_private.clear_rfsource_up_conv_oneof",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_امسح_يفساورك_دون_كونف_ونيوف": "octave_sdk.connectivity.connectivity_util_private.clear_ifsource_down_conv_oneof",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_اسم": "octave_sdk.connectivity.connectivity_util_private.get_rf_source_name",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_فروم_سينث_بانيل_اوتبوت": "octave_sdk.connectivity.connectivity_util_private.get_rf_source_from_synth_panel_output",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_رف_ساورك_نوع": "octave_sdk.connectivity.connectivity_util_private.get_rf_source_type",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_جلب_يف_ساورك_نوع": "octave_sdk.connectivity.connectivity_util_private.get_if_source_type",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_رف_ساورك_نوع": "octave_sdk.connectivity.connectivity_util_private.RfSourceType",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_فاليدات_رف_ساورك_نوع": "octave_sdk.connectivity.connectivity_util_private.validate_rf_source_type",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_بريفات_يف_ساورك_نوع": "octave_sdk.connectivity.connectivity_util_private.IfSourceType",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وتيل_سلوت_فهرس_إلى_بانيل_مابينج": "octave_sdk.connectivity.connectivity_util.slot_index_to_panel_mapping",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وكتاف_LO_ساورك": "octave_sdk.connectivity.connectivity.OctaveLOSource",
    "وكتاف_سدك_كونيكتيفيتي_كونيكتيفيتي_وكتاف_اوتبوت": "octave_sdk.connectivity.connectivity.OctaveOutput",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_رف_ساورك_نوع_استثناء": "octave_sdk.connectivity.exceptions.RfSourceTypeException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_كونيكتيفيتي_استثناء": "octave_sdk.connectivity.exceptions.ConnectivityException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_لو_ساورك_قيمة_استثناء": "octave_sdk.connectivity.exceptions.LoSourceValueException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_لوباك_إعداد_استثناء": "octave_sdk.connectivity.exceptions.LoopbackConfigException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_يكسبلور_ريسبونس_استثناء": "octave_sdk.connectivity.exceptions.ExploreResponseException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_يكستيرنال_ينبوت_نوع_استثناء": "octave_sdk.connectivity.exceptions.ExternalInputTypeException",
    "وكتاف_سدك_كونيكتيفيتي_يكسيبتيونس_ينفاليد_يدينتيتي_استثناء": "octave_sdk.connectivity.exceptions.InvalidIdentityException",
    "وكتاف_سدك_هيلث_كلينت_هيلث_كلينت": "octave_sdk.health_client.HealthClient",
    "وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_إيقاف": "octave_sdk.health_client.HealthClient.stop",
    "وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_بدء": "octave_sdk.health_client.HealthClient.start",
    "وكتاف_سدك_هيلث_كلينت_هيلث_كلينت_شغّل_ونك": "octave_sdk.health_client.HealthClient.run_once",
    "وكتاف_سدك_هيلث_مونيتور_هيلث_مونيتور": "octave_sdk.health_monitor.HealthMonitor",
    "وكتاف_سدك_هيلث_مونيتور_هيلث_مونيتور_شغّل_ونك": "octave_sdk.health_monitor.HealthMonitor.run_once",
    "وكتاف_سدك_وكتاف_IF_نمط": "octave_sdk.octave.IFMode",
    "وكتاف_سدك_وكتاف_RF_اوتبوت": "octave_sdk.octave.RFOutput",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_اوتبوت": "octave_sdk.octave.RFOutput.get_output",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_تيمبيراتور": "octave_sdk.octave.RFOutput.get_temperature",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_جين": "octave_sdk.octave.RFOutput.get_gain",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_ساورسيس": "octave_sdk.octave.RFOutput.get_lo_sources",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_ساورك": "octave_sdk.octave.RFOutput.get_lo_source",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_لو_فريكوينسي": "octave_sdk.octave.RFOutput.get_lo_frequency",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_جلب_يق_تشانيلس": "octave_sdk.octave.RFOutput.get_iq_channels",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_اوتبوت": "octave_sdk.octave.RFOutput.set_output",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_جين": "octave_sdk.octave.RFOutput.set_gain",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_لو_ساورك": "octave_sdk.octave.RFOutput.set_lo_source",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_ضبط_لو_فريكوينسي": "octave_sdk.octave.RFOutput.set_lo_frequency",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_لو_ساورك_خيار": "octave_sdk.octave.RFOutputLoSourceOption",
    "وكتاف_سدك_وكتاف_RF_اوتبوت_نمط": "octave_sdk.octave.RFOutputMode",
    "وكتاف_سدك_وكتاف_RF_اوتبوتس": "octave_sdk.octave.RFOutputs",
    "وكتاف_سدك_وكتاف_RF_ينبوت": "octave_sdk.octave.RFInput",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_تيمبيراتور": "octave_sdk.octave.RFInput.get_temperature",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_رف_ساورك": "octave_sdk.octave.RFInput.get_rf_source",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_ساورسيس": "octave_sdk.octave.RFInput.get_lo_sources",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_ساورك": "octave_sdk.octave.RFInput.get_lo_source",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_لو_فريكوينسي": "octave_sdk.octave.RFInput.get_lo_frequency",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_يف_نمط_ق": "octave_sdk.octave.RFInput.get_if_mode_q",
    "وكتاف_سدك_وكتاف_RF_ينبوت_جلب_يف_نمط_ي": "octave_sdk.octave.RFInput.get_if_mode_i",
    "وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_رف_ساورك": "octave_sdk.octave.RFInput.set_rf_source",
    "وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_لو_ساورك": "octave_sdk.octave.RFInput.set_lo_source",
    "وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_لو_فريكوينسي": "octave_sdk.octave.RFInput.set_lo_frequency",
    "وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_يف_نمط_ق": "octave_sdk.octave.RFInput.set_if_mode_q",
    "وكتاف_سدك_وكتاف_RF_ينبوت_ضبط_يف_نمط_ي": "octave_sdk.octave.RFInput.set_if_mode_i",
    "وكتاف_سدك_وكتاف_RF_ينبوت_لو_ساورك_خيار": "octave_sdk.octave.RFInputLoSourceOption",
    "وكتاف_سدك_وكتاف_RF_ينبوتس": "octave_sdk.octave.RFInputs",
    "وكتاف_سدك_وكتاف_اسينك_ثريد_كونيكتيون_ديتيلس": "octave_sdk.octave_async_thread.ConnectionDetails",
    "وكتاف_سدك_وكتاف_اسينك_ثريد_يفينت_لوب_ثريد": "octave_sdk.octave_async_thread.EventLoopThread",
    "وكتاف_سدك_وكتاف_اسينك_ثريد_يفينت_لوب_ثريد_إيقاف": "octave_sdk.octave_async_thread.EventLoopThread.stop",
    "وكتاف_سدك_وكتاف_كلوك_فريكوينسي": "octave_sdk.octave.ClockFrequency",
    "وكتاف_سدك_وكتاف_كلوك_معلومات": "octave_sdk.octave.ClockInfo",
    "وكتاف_سدك_وكتاف_كلوك_نوع": "octave_sdk.octave.ClockType",
    "وكتاف_سدك_وكتاف_وكتاف": "octave_sdk.octave.Octave",
    "وكتاف_سدك_وكتاف_وكتاف_بدء_باتش_نمط": "octave_sdk.octave.Octave.start_batch_mode",
    "وكتاف_سدك_وكتاف_وكتاف_بيرفورم_هيلثتشيك": "octave_sdk.octave.Octave.perform_healthcheck",
    "وكتاف_سدك_وكتاف_وكتاف_جلب_ديتيلس": "octave_sdk.octave.Octave.get_details",
    "وكتاف_سدك_وكتاف_وكتاف_جلب_فيرسيون": "octave_sdk.octave.Octave.get_version",
    "وكتاف_سدك_وكتاف_وكتاف_جلب_كلوك": "octave_sdk.octave.Octave.get_clock",
    "وكتاف_سدك_وكتاف_وكتاف_ديتيلس": "octave_sdk.octave.OctaveDetails",
    "وكتاف_سدك_وكتاف_وكتاف_ريستور_افتراضي_حالة": "octave_sdk.octave.Octave.restore_default_state",
    "وكتاف_سدك_وكتاف_وكتاف_ريستور_حالة": "octave_sdk.octave.Octave.restore_state",
    "وكتاف_سدك_وكتاف_وكتاف_ريسيت": "octave_sdk.octave.Octave.reset",
    "وكتاف_سدك_وكتاف_وكتاف_ساف_افتراضي_حالة": "octave_sdk.octave.Octave.save_default_state",
    "وكتاف_سدك_وكتاف_وكتاف_سنابشوت_حالة": "octave_sdk.octave.Octave.snapshot_state",
    "وكتاف_سدك_وكتاف_وكتاف_ضبط_كلوك": "octave_sdk.octave.Octave.set_clock",
    "وكتاف_سدك_وكتاف_وكتاف_نهاية_باتش_نمط": "octave_sdk.octave.Octave.end_batch_mode",
    "وكتاف_سدك_وكتاف_ونابل_إلى_ضبط_فريكوينسي_خطأ": "octave_sdk.octave.UnableToSetFrequencyError",
}

QM_OCTAVE_CONSTS = {
    "وكتاف_سدك_هيلث_كلينت_NUM_كونيكتيون_ريتريس": "octave_sdk.health_client.NUM_CONNECTION_RETRIES",
    "وكتاف_سدك_وكتاف_اسينك_ثريد_BASE_مهلة": "octave_sdk.octave_async_thread.BASE_TIMEOUT",
    "وكتاف_سدك_وكتاف_اسينك_ثريد_MAX_ميساج_SIZE": "octave_sdk.octave_async_thread.MAX_MESSAGE_SIZE",
    "وكتاف_سدك_وكتاف_افتراضي_STATE": "octave_sdk.octave.DEFAULT_STATE",
}

IMPORT_MODULES = ['octave_sdk', 'octave_sdk.batch', 'octave_sdk.conflict_exceptions', 'octave_sdk.conflict_manager', 'octave_sdk.connectivity.connectivity', 'octave_sdk.connectivity.connectivity_filter', 'octave_sdk.connectivity.connectivity_util', 'octave_sdk.connectivity.connectivity_util_private', 'octave_sdk.connectivity.exceptions', 'octave_sdk.health_client', 'octave_sdk.health_monitor', 'octave_sdk.octave', 'octave_sdk.octave_async_thread', 'octave_sdk.singleton']
IMPORT_CHECK = r"(?<![\w.])(?:octave_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QM_OCTAVE_HELP = [
    "# qm_octave - مكتبة octave_sdk للغة APL",
]

_QM_OCTAVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qm_octave_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QM_OCTAVE_CONSTS:
        return QM_OCTAVE_CONSTS[word]
    if word in QM_OCTAVE_FUNCS:
        return QM_OCTAVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QM_OCTAVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QM_OCTAVE_TOKEN.sub(_qm_octave_replace, text)
