"""مولّد تلقائياً — مكتبة dedi_link لـ APL.

مكتبة dedi_link للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dedi_link، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEDI_LINK_FUNCS = {
    "ديدي_لينك_موديل_أساس_جسون_موديل": "dedi_link.model.base.JsonModel",
    "ديدي_لينك_موديل_أساس_جسون_موديل_موديل_فرّغ": "dedi_link.model.base.JsonModel.model_dump",
    "ديدي_لينك_موديل_أساس_جسون_موديل_موديل_فرّغ_جسون": "dedi_link.model.base.JsonModel.model_dump_json",
    "ديدي_لينك_موديل_كريبتو_مفتاح_كريبتو_مفتاح": "dedi_link.model.crypto_key.CryptoKey",
    "ديدي_لينك_موديل_كريبتو_مفتاح_يك_384_بريفات_مفتاح": "dedi_link.model.crypto_key.Ec384PrivateKey",
    "ديدي_لينك_موديل_كريبتو_مفتاح_يك_384_بوبليك_مفتاح": "dedi_link.model.crypto_key.Ec384PublicKey",
    "ديدي_لينك_موديل_نود_نود": "dedi_link.model.node.Node",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ريكويست_اوث_ريكويست": "dedi_link.model.network_message.auth_message.request.AuthRequest",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ريكويست_ريسبونس_اوث_ريكويست_ريسبونس": "dedi_link.model.network_message.auth_message.request_response.AuthRequestResponse",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_كونيكت_اوث_كونيكت": "dedi_link.model.network_message.auth_message.connect.AuthConnect",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_نوتيفيكاتيون_اوث_نوتيفيكاتيون": "dedi_link.model.network_message.auth_message.notification.AuthNotification",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ينفيت_اوث_ينفيت": "dedi_link.model.network_message.auth_message.invite.AuthInvite",
    "ديدي_لينك_موديل_نيتورك_ميساج_اوث_ميساج_ينفيت_ريسبونس_اوث_ينفيت_ريسبونس": "dedi_link.model.network_message.auth_message.invite_response.AuthInviteResponse",
    "ديدي_لينك_موديل_نيتورك_ميساج_تزامن_ميساج_ريكويست_تزامن_ريكويست": "dedi_link.model.network_message.sync_message.request.SyncRequest",
    "ديدي_لينك_موديل_نيتورك_ميساج_تزامن_ميساج_نود_تزامن_نود": "dedi_link.model.network_message.sync_message.node.SyncNode",
    "ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ريسبونس_راوت_ريسبونس": "dedi_link.model.network_message.route_message.response.RouteResponse",
    "ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ريكويست_راوت_ريكويست": "dedi_link.model.network_message.route_message.request.RouteRequest",
    "ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_نوتيفيكاتيون_راوت_نوتيفيكاتيون": "dedi_link.model.network_message.route_message.notification.RouteNotification",
    "ديدي_لينك_موديل_نيتورك_ميساج_راوت_ميساج_ينفيلوب_راوت_ينفيلوب": "dedi_link.model.network_message.route_message.envelope.RouteEnvelope",
    "ديدي_لينك_موديل_نيتورك_ميساج_ماناجيمينت_مفتاح_نيتورك_ماناجيمينت_مفتاح": "dedi_link.model.network_message.management_key.NetworkManagementKey",
    "ديدي_لينك_موديل_نيتورك_ميساج_ميساج_ميتاداتا_ميساج_ميتاداتا": "dedi_link.model.network_message.message_metadata.MessageMetadata",
    "ديدي_لينك_موديل_نيتورك_ميساج_نيتورك_ميساج_نيتورك_ميساج": "dedi_link.model.network_message.network_message.NetworkMessage",
    "ديدي_لينك_موديل_نيتورك_نيتورك": "dedi_link.model.network.Network",
    "ديدي_لينك_موديل_وسير_وسير": "dedi_link.model.user.User",
    "ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير": "dedi_link.etc.libpow.libpow.PowDriver",
    "ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_سولف": "dedi_link.etc.libpow.libpow.PowDriver.solve",
    "ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_سولف_اسينك": "dedi_link.etc.libpow.libpow.PowDriver.solve_async",
    "ديدي_لينك_يتك_ليبو_ليبو_بو_دريفير_فاليدات": "dedi_link.etc.libpow.libpow.PowDriver.validate",
    "ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس": "dedi_link.etc.enums.AuthMessageStatus",
    "ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع": "dedi_link.etc.enums.AuthNotificationType",
    "ديدي_لينك_يتك_ينومس_ترانسبورت_نوع": "dedi_link.etc.enums.TransportType",
    "ديدي_لينك_يتك_ينومس_تزامن_ريكويست_نوع": "dedi_link.etc.enums.SyncRequestType",
    "ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع": "dedi_link.etc.enums.ConnectivityType",
    "ديدي_لينك_يتك_ينومس_ميساج_نوع": "dedi_link.etc.enums.MessageType",
}

DEDI_LINK_CONSTS = {
    "ديدي_لينك_يتك_ينومس_BASE_باكاج": "dedi_link.etc.enums.BASE_PACKAGE",
    "ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_اكسيبتيد": "dedi_link.etc.enums.AuthMessageStatus.ACCEPTED",
    "ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_بيندينج": "dedi_link.etc.enums.AuthMessageStatus.PENDING",
    "ديدي_لينك_يتك_ينومس_اوث_ميساج_ستاتوس_ريجيكتيد": "dedi_link.etc.enums.AuthMessageStatus.REJECTED",
    "ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع_جوينينج": "dedi_link.etc.enums.AuthNotificationType.JOINING",
    "ديدي_لينك_يتك_ينومس_اوث_نوتيفيكاتيون_نوع_ليفينج": "dedi_link.etc.enums.AuthNotificationType.LEAVING",
    "ديدي_لينك_يتك_ينومس_ترانسبورت_نوع_SSE": "dedi_link.etc.enums.TransportType.SSE",
    "ديدي_لينك_يتك_ينومس_ترانسبورت_نوع_ويبسوكيت": "dedi_link.etc.enums.TransportType.WEBSOCKET",
    "ديدي_لينك_يتك_ينومس_تزامن_ريكويست_نوع_ينستانك": "dedi_link.etc.enums.SyncRequestType.INSTANCE",
    "ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_PROXY": "dedi_link.etc.enums.ConnectivityType.PROXY",
    "ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_ديريكت": "dedi_link.etc.enums.ConnectivityType.DIRECT",
    "ديدي_لينك_يتك_ينومس_كونيكتيفيتي_نوع_وفلين": "dedi_link.etc.enums.ConnectivityType.OFFLINE",
}

IMPORT_MODULES = ['dedi_link', 'dedi_link.etc.enums', 'dedi_link.etc.libpow.libpow', 'dedi_link.model.base', 'dedi_link.model.crypto_key', 'dedi_link.model.network', 'dedi_link.model.network_message.auth_message.connect', 'dedi_link.model.network_message.auth_message.invite', 'dedi_link.model.network_message.auth_message.invite_response', 'dedi_link.model.network_message.auth_message.notification', 'dedi_link.model.network_message.auth_message.request', 'dedi_link.model.network_message.auth_message.request_response', 'dedi_link.model.network_message.management_key', 'dedi_link.model.network_message.message_metadata', 'dedi_link.model.network_message.network_message', 'dedi_link.model.network_message.route_message.envelope', 'dedi_link.model.network_message.route_message.notification', 'dedi_link.model.network_message.route_message.request', 'dedi_link.model.network_message.route_message.response', 'dedi_link.model.network_message.sync_message.node', 'dedi_link.model.network_message.sync_message.request', 'dedi_link.model.node', 'dedi_link.model.user']
IMPORT_CHECK = r"(?<![\w.])(?:dedi_link)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEDI_LINK_HELP = [
    "# dedi_link - مكتبة dedi_link للغة APL",
]

_DEDI_LINK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dedi_link_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEDI_LINK_CONSTS:
        return DEDI_LINK_CONSTS[word]
    if word in DEDI_LINK_FUNCS:
        return DEDI_LINK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEDI_LINK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEDI_LINK_TOKEN.sub(_dedi_link_replace, text)
