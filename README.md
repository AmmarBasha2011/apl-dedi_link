Last updated: 2026-12-28

# مكتبة dedi_link للغة APL

مكتبة dedi_link للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dedi_link`.

## التثبيت

```
عمار مكتبة تحميل dedi_link
```

أو من داخل مشروعك:

```apl
استورد dedi_link
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dedi_link`، فلازم تكون متسطبة:

```
pip install dedi_link
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 34، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديدي_لينك_موديل_أساس_جسون_موديل` | `dedi_link.model.base.JsonModel` | دالة |
| `ديدي_لينك_موديل_أساس_جسون_موديل_موديل_فرّغ` | `dedi_link.model.base.JsonModel.model_dump` | دالة |
| `ديدي_لينك_موديل_أساس_جسون_موديل_موديل_فرّغ_جسون` | `dedi_link.model.base.JsonModel.model_dump_json` | دالة |
| `ديدي_لينك_موديل_كريبتو_مفتاح_كريبتو_مفتاح` | `dedi_link.model.crypto_key.CryptoKey` | دالة |
| `ديدي_لينك_موديل_كريبتو_مفتاح_يك_384_بريفات_مفتاح` | `dedi_link.model.crypto_key.Ec384PrivateKey` | دالة |
| `ديدي_لينك_موديل_كريبتو_مفتاح_يك_384_بوبليك_مفتاح` | `dedi_link.model.crypto_key.Ec384PublicKey` | دالة |
| `ديدي_لينك_موديل_نود_نود` | `dedi_link.model.node.Node` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ريكويست_اوث_ريكويست` | `dedi_link.model.network_message.auth_message.request.AuthRequest` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ريكويست_ريسبونس_اوث_ريكويست_ريسبونس` | `dedi_link.model.network_message.auth_message.request_response.AuthRequestResponse` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_كونيكت_اوث_كونيكت` | `dedi_link.model.network_message.auth_message.connect.AuthConnect` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_نوتيفيكاتيون_اوث_نوتيفيكاتيون` | `dedi_link.model.network_message.auth_message.notification.AuthNotification` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ينفيت_اوث_ينفيت` | `dedi_link.model.network_message.auth_message.invite.AuthInvite` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ينفيت_ريسبونس_اوث_ينفيت_ريسبونس` | `dedi_link.model.network_message.auth_message.invite_response.AuthInviteResponse` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_تزامن_ميساج_ريكويست_تزامن_ريكويست` | `dedi_link.model.network_message.sync_message.request.SyncRequest` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_تزامن_ميساج_نود_تزامن_نود` | `dedi_link.model.network_message.sync_message.node.SyncNode` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ريسبونس_راوت_ريسبونس` | `dedi_link.model.network_message.route_message.response.RouteResponse` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ريكويست_راوت_ريكويست` | `dedi_link.model.network_message.route_message.request.RouteRequest` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_نوتيفيكاتيون_راوت_نوتيفيكاتيون` | `dedi_link.model.network_message.route_message.notification.RouteNotification` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ينفيلوب_راوت_ينفيلوب` | `dedi_link.model.network_message.route_message.envelope.RouteEnvelope` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_ماناجيمينت_مفتاح_نيتورك_ماناجيمينت_مفتاح` | `dedi_link.model.network_message.management_key.NetworkManagementKey` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_ميساج_ميتاداتا_ميساج_ميتاداتا` | `dedi_link.model.network_message.message_metadata.MessageMetadata` | دالة |
| `ديدي_لينك_موديل_نيتورك_ميساج_نيتورك_ميساج_نيتورك_ميساج` | `dedi_link.model.network_message.network_message.NetworkMessage` | دالة |
| `ديدي_لينك_موديل_نيتورك_نيتورك` | `dedi_link.model.network.Network` | دالة |
| `ديدي_لينك_موديل_وسير_وسير` | `dedi_link.model.user.User` | دالة |
| `ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير` | `dedi_link.etc.libpow.libpow.PowDriver` | دالة |
| `ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_سولف` | `dedi_link.etc.libpow.libpow.PowDriver.solve` | دالة |
| `ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_سولف_اسينك` | `dedi_link.etc.libpow.libpow.PowDriver.solve_async` | دالة |
| `ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_فاليدات` | `dedi_link.etc.libpow.libpow.PowDriver.validate` | دالة |
| `ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس` | `dedi_link.etc.enums.AuthMessageStatus` | دالة |
| `ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع` | `dedi_link.etc.enums.AuthNotificationType` | دالة |
| `ديدي_لينك_يتك_ينومس_ترانسبورت_نوع` | `dedi_link.etc.enums.TransportType` | دالة |
| `ديدي_لينك_يتك_ينومس_تزامن_ريكويست_نوع` | `dedi_link.etc.enums.SyncRequestType` | دالة |
| `ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع` | `dedi_link.etc.enums.ConnectivityType` | دالة |
| `ديدي_لينك_يتك_ينومس_ميساج_نوع` | `dedi_link.etc.enums.MessageType` | دالة |
| `ديدي_لينك_يتك_ينومس_BASE_باكاج` | `dedi_link.etc.enums.BASE_PACKAGE` | ثابت |
| `ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_اكسيبتيد` | `dedi_link.etc.enums.AuthMessageStatus.ACCEPTED` | ثابت |
| `ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_بيندينج` | `dedi_link.etc.enums.AuthMessageStatus.PENDING` | ثابت |
| `ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_ريجيكتيد` | `dedi_link.etc.enums.AuthMessageStatus.REJECTED` | ثابت |
| `ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع_جوينينج` | `dedi_link.etc.enums.AuthNotificationType.JOINING` | ثابت |
| `ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع_ليفينج` | `dedi_link.etc.enums.AuthNotificationType.LEAVING` | ثابت |
| `ديدي_لينك_يتك_ينومس_ترانسبورت_نوع_SSE` | `dedi_link.etc.enums.TransportType.SSE` | ثابت |
| `ديدي_لينك_يتك_ينومس_ترانسبورت_نوع_ويبسوكيت` | `dedi_link.etc.enums.TransportType.WEBSOCKET` | ثابت |
| `ديدي_لينك_يتك_ينومس_تزامن_ريكويست_نوع_ينستانك` | `dedi_link.etc.enums.SyncRequestType.INSTANCE` | ثابت |
| `ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_PROXY` | `dedi_link.etc.enums.ConnectivityType.PROXY` | ثابت |
| `ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_ديريكت` | `dedi_link.etc.enums.ConnectivityType.DIRECT` | ثابت |
| `ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_وفلين` | `dedi_link.etc.enums.ConnectivityType.OFFLINE` | ثابت |
