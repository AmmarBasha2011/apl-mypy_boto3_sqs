"""مولّد تلقائياً — مكتبة mypy_boto3_sqs لـ APL.

مكتبة mypy_boto3_sqs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_sqs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_SQS_FUNCS = {
    "ميبي_بوتو_3_سقس_باجيناتور_قائمة_ديد_ليتير_ساورك_كويويس_باجيناتور": "mypy_boto3_sqs.paginator.ListDeadLetterSourceQueuesPaginator",
    "ميبي_بوتو_3_سقس_باجيناتور_قائمة_ديد_ليتير_ساورك_كويويس_باجيناتور_باجينات": "mypy_boto3_sqs.paginator.ListDeadLetterSourceQueuesPaginator.paginate",
    "ميبي_بوتو_3_سقس_باجيناتور_قائمة_كويويس_باجيناتور": "mypy_boto3_sqs.paginator.ListQueuesPaginator",
    "ميبي_بوتو_3_سقس_باجيناتور_قائمة_كويويس_باجيناتور_باجينات": "mypy_boto3_sqs.paginator.ListQueuesPaginator.paginate",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_ريساورك_ميتا": "mypy_boto3_sqs.service_resource.SQSResourceMeta",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك": "mypy_boto3_sqs.service_resource.SQSServiceResource",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك_إنشاء_كويوي": "mypy_boto3_sqs.service_resource.SQSServiceResource.create_queue",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك_جلب_افيلابل_سوبريساورسيس": "mypy_boto3_sqs.service_resource.SQSServiceResource.get_available_subresources",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك_جلب_كويوي_حسب_اسم": "mypy_boto3_sqs.service_resource.SQSServiceResource.get_queue_by_name",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك_كويوي": "mypy_boto3_sqs.service_resource.SQSServiceResource.Queue",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_SQS_سيرفيك_ريساورك_ميساج": "mypy_boto3_sqs.service_resource.SQSServiceResource.Message",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون_باج_حجم": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection.page_size",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون_باجيس": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection.pages",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون_حد": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection.limit",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون_صفّي": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection.filter",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_سيرفيك_ريساورك_كويويس_كوليكتيون_كل": "mypy_boto3_sqs.service_resource.ServiceResourceQueuesCollection.all",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي": "mypy_boto3_sqs.service_resource.Queue",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_أضف_بيرميسيون": "mypy_boto3_sqs.service_resource.Queue.add_permission",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_احذف": "mypy_boto3_sqs.service_resource.Queue.delete",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_احذف_بيرميسيون": "mypy_boto3_sqs.service_resource.Queue.remove_permission",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_احذف_ميساجيس": "mypy_boto3_sqs.service_resource.Queue.delete_messages",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_بورج": "mypy_boto3_sqs.service_resource.Queue.purge",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_تشانج_ميساج_فيسيبيليتي_باتش": "mypy_boto3_sqs.service_resource.Queue.change_message_visibility_batch",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_جلب_افيلابل_سوبريساورسيس": "mypy_boto3_sqs.service_resource.Queue.get_available_subresources",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_حمّل": "mypy_boto3_sqs.service_resource.Queue.load",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون_باج_حجم": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection.page_size",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون_باجيس": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection.pages",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون_حد": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection.limit",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون_صفّي": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection.filter",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ديد_ليتير_ساورك_كويويس_كوليكتيون_كل": "mypy_boto3_sqs.service_resource.QueueDeadLetterSourceQueuesCollection.all",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ريسيف_ميساجيس": "mypy_boto3_sqs.service_resource.Queue.receive_messages",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ريلود": "mypy_boto3_sqs.service_resource.Queue.reload",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_سيند_ميساج": "mypy_boto3_sqs.service_resource.Queue.send_message",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_سيند_ميساجيس": "mypy_boto3_sqs.service_resource.Queue.send_messages",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ضبط_اتريبوتيس": "mypy_boto3_sqs.service_resource.Queue.set_attributes",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_كويوي_ميساج": "mypy_boto3_sqs.service_resource.Queue.Message",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_ميساج": "mypy_boto3_sqs.service_resource.Message",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_ميساج_احذف": "mypy_boto3_sqs.service_resource.Message.delete",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_ميساج_تشانج_فيسيبيليتي": "mypy_boto3_sqs.service_resource.Message.change_visibility",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_ميساج_جلب_افيلابل_سوبريساورسيس": "mypy_boto3_sqs.service_resource.Message.get_available_subresources",
    "ميبي_بوتو_3_سقس_سيرفيك_ريساورك_ميساج_كويوي": "mypy_boto3_sqs.service_resource.Message.Queue",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت": "mypy_boto3_sqs.client.SQSClient",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_أضف_بيرميسيون": "mypy_boto3_sqs.client.SQSClient.add_permission",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_إنشاء_كويوي": "mypy_boto3_sqs.client.SQSClient.create_queue",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_احذف_بيرميسيون": "mypy_boto3_sqs.client.SQSClient.remove_permission",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_احذف_كويوي": "mypy_boto3_sqs.client.SQSClient.delete_queue",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_احذف_ميساج": "mypy_boto3_sqs.client.SQSClient.delete_message",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_احذف_ميساج_باتش": "mypy_boto3_sqs.client.SQSClient.delete_message_batch",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_بدء_ميساج_موف_تاسك": "mypy_boto3_sqs.client.SQSClient.start_message_move_task",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_بورج_كويوي": "mypy_boto3_sqs.client.SQSClient.purge_queue",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_تاج_كويوي": "mypy_boto3_sqs.client.SQSClient.tag_queue",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_تشانج_ميساج_فيسيبيليتي": "mypy_boto3_sqs.client.SQSClient.change_message_visibility",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_تشانج_ميساج_فيسيبيليتي_باتش": "mypy_boto3_sqs.client.SQSClient.change_message_visibility_batch",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_جلب_باجيناتور": "mypy_boto3_sqs.client.SQSClient.get_paginator",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_جلب_كويوي_اتريبوتيس": "mypy_boto3_sqs.client.SQSClient.get_queue_attributes",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_جلب_كويوي_ورل": "mypy_boto3_sqs.client.SQSClient.get_queue_url",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_sqs.client.SQSClient.generate_presigned_url",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_ريسيف_ميساج": "mypy_boto3_sqs.client.SQSClient.receive_message",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_سيند_ميساج": "mypy_boto3_sqs.client.SQSClient.send_message",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_سيند_ميساج_باتش": "mypy_boto3_sqs.client.SQSClient.send_message_batch",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_ضبط_كويوي_اتريبوتيس": "mypy_boto3_sqs.client.SQSClient.set_queue_attributes",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_قائمة_ديد_ليتير_ساورك_كويويس": "mypy_boto3_sqs.client.SQSClient.list_dead_letter_source_queues",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_قائمة_كويوي_تاجس": "mypy_boto3_sqs.client.SQSClient.list_queue_tags",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_قائمة_كويويس": "mypy_boto3_sqs.client.SQSClient.list_queues",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_قائمة_ميساج_موف_تاسكس": "mypy_boto3_sqs.client.SQSClient.list_message_move_tasks",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_كان_باجينات": "mypy_boto3_sqs.client.SQSClient.can_paginate",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_كانسيل_ميساج_موف_تاسك": "mypy_boto3_sqs.client.SQSClient.cancel_message_move_task",
    "ميبي_بوتو_3_سقس_كلينت_SQS_كلينت_ونتاج_كويوي": "mypy_boto3_sqs.client.SQSClient.untag_queue",
    "ميبي_بوتو_3_سقس_كلينت_يكسيبتيونس": "mypy_boto3_sqs.client.Exceptions",
    "ميبي_بوتو_3_سقس_نوع_ديفس_أضف_بيرميسيون_ريكويست_كويوي_أضف_بيرميسيون_نوع_ديف": "mypy_boto3_sqs.type_defs.AddPermissionRequestQueueAddPermissionTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_أضف_بيرميسيون_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.AddPermissionRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_إنشاء_كويوي_ريكويست_سيرفيك_ريساورك_إنشاء_كويوي_نوع_ديف": "mypy_boto3_sqs.type_defs.CreateQueueRequestServiceResourceCreateQueueTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_إنشاء_كويوي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.CreateQueueRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_إنشاء_كويوي_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.CreateQueueResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_بيرميسيون_ريكويست_كويوي_احذف_بيرميسيون_نوع_ديف": "mypy_boto3_sqs.type_defs.RemovePermissionRequestQueueRemovePermissionTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_بيرميسيون_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.RemovePermissionRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_كويوي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteQueueRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_باتش_ريكويست_كويوي_احذف_ميساجيس_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageBatchRequestQueueDeleteMessagesTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_باتش_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageBatchRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_باتش_ريكويست_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageBatchRequestEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_باتش_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageBatchResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_باتش_نتيجة_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageBatchResultEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_احذف_ميساج_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.DeleteMessageRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_باتش_نتيجة_خطأ_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.BatchResultErrorEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_باجيناتور_إعداد_نوع_ديف": "mypy_boto3_sqs.type_defs.PaginatorConfigTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_بدء_ميساج_موف_تاسك_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.StartMessageMoveTaskRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_بدء_ميساج_موف_تاسك_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.StartMessageMoveTaskResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_بورج_كويوي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.PurgeQueueRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تاج_كويوي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.TagQueueRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_باتش_ريكويست_كويوي_تشانج_ميساج_فيسيبيليتي_باتش_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityBatchRequestQueueChangeMessageVisibilityBatchTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_باتش_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityBatchRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_باتش_ريكويست_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityBatchRequestEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_باتش_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityBatchResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_باتش_نتيجة_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityBatchResultEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_ريكويست_ميساج_تشانج_فيسيبيليتي_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityRequestMessageChangeVisibilityTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_تشانج_ميساج_فيسيبيليتي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ChangeMessageVisibilityRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_جلب_كويوي_اتريبوتيس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.GetQueueAttributesRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_جلب_كويوي_اتريبوتيس_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.GetQueueAttributesResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_جلب_كويوي_ورل_ريكويست_سيرفيك_ريساورك_جلب_كويوي_حسب_اسم_نوع_ديف": "mypy_boto3_sqs.type_defs.GetQueueUrlRequestServiceResourceGetQueueByNameTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_جلب_كويوي_ورل_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.GetQueueUrlRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_جلب_كويوي_ورل_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.GetQueueUrlResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_sqs.type_defs.ResponseMetadataTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ريسيف_ميساج_ريكويست_كويوي_ريسيف_ميساجيس_نوع_ديف": "mypy_boto3_sqs.type_defs.ReceiveMessageRequestQueueReceiveMessagesTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ريسيف_ميساج_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ReceiveMessageRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ريسيف_ميساج_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ReceiveMessageResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_باتش_ريكويست_كويوي_سيند_ميساجيس_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageBatchRequestQueueSendMessagesTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_باتش_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageBatchRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_باتش_ريكويست_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageBatchRequestEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_باتش_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageBatchResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_باتش_نتيجة_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageBatchResultEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_ريكويست_كويوي_سيند_ميساج_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageRequestQueueSendMessageTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_سيند_ميساج_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.SendMessageResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ضبط_كويوي_اتريبوتيس_ريكويست_كويوي_ضبط_اتريبوتيس_نوع_ديف": "mypy_boto3_sqs.type_defs.SetQueueAttributesRequestQueueSetAttributesTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ضبط_كويوي_اتريبوتيس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.SetQueueAttributesRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ديد_ليتير_ساورك_كويويس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_sqs.type_defs.ListDeadLetterSourceQueuesRequestPaginateTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ديد_ليتير_ساورك_كويويس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ListDeadLetterSourceQueuesRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ديد_ليتير_ساورك_كويويس_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ListDeadLetterSourceQueuesResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_كويوي_تاجس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ListQueueTagsRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_كويوي_تاجس_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ListQueueTagsResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_كويويس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_sqs.type_defs.ListQueuesRequestPaginateTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_كويويس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ListQueuesRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_كويويس_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ListQueuesResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ميساج_موف_تاسكس_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.ListMessageMoveTasksRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ميساج_موف_تاسكس_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.ListMessageMoveTasksResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_قائمة_ميساج_موف_تاسكس_نتيجة_ينتري_نوع_ديف": "mypy_boto3_sqs.type_defs.ListMessageMoveTasksResultEntryTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_كانسيل_ميساج_موف_تاسك_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.CancelMessageMoveTaskRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_كانسيل_ميساج_موف_تاسك_نتيجة_نوع_ديف": "mypy_boto3_sqs.type_defs.CancelMessageMoveTaskResultTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ميساج_اتريبوت_قيمة_اوتبوت_نوع_ديف": "mypy_boto3_sqs.type_defs.MessageAttributeValueOutputTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ميساج_اتريبوت_قيمة_نوع_ديف": "mypy_boto3_sqs.type_defs.MessageAttributeValueTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ميساج_سيستيم_اتريبوت_قيمة_نوع_ديف": "mypy_boto3_sqs.type_defs.MessageSystemAttributeValueTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ميساج_نوع_ديف": "mypy_boto3_sqs.type_defs.MessageTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_ونتاج_كويوي_ريكويست_نوع_ديف": "mypy_boto3_sqs.type_defs.UntagQueueRequestTypeDef",
    "ميبي_بوتو_3_سقس_نوع_ديفس_يمبتي_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_sqs.type_defs.EmptyResponseMetadataTypeDef",
}

MYPY_BOTO3_SQS_CONSTS = {
    "ميبي_بوتو_3_سقس_باجيناتور_TYPE_تشيكينج": "mypy_boto3_sqs.paginator.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_boto3_sqs', 'mypy_boto3_sqs.client', 'mypy_boto3_sqs.paginator', 'mypy_boto3_sqs.service_resource', 'mypy_boto3_sqs.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_sqs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_SQS_HELP = [
    "# mypy_boto3_sqs - مكتبة mypy_boto3_sqs للغة APL",
]

_MYPY_BOTO3_SQS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_sqs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_SQS_CONSTS:
        return MYPY_BOTO3_SQS_CONSTS[word]
    if word in MYPY_BOTO3_SQS_FUNCS:
        return MYPY_BOTO3_SQS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_SQS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_SQS_TOKEN.sub(_mypy_boto3_sqs_replace, text)
