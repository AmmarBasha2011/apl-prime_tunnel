"""مولّد تلقائياً — مكتبة prime_tunnel لـ APL.

مكتبة prime_tunnel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prime_tunnel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRIME_TUNNEL_FUNCS = {
    "بريم_تونيل_بيناري_جلب_فربك_مسار": "prime_tunnel.binary.get_frpc_path",
    "بريم_تونيل_تونيل_تونيل": "prime_tunnel.tunnel.Tunnel",
    "بريم_تونيل_تونيل_تونيل_إيقاف": "prime_tunnel.tunnel.Tunnel.stop",
    "بريم_تونيل_تونيل_تونيل_بدء": "prime_tunnel.tunnel.Tunnel.start",
    "بريم_تونيل_تونيل_تونيل_تزامن_إيقاف": "prime_tunnel.tunnel.Tunnel.sync_stop",
    "بريم_تونيل_تونيل_تونيل_تشيك_ريجيستيريد": "prime_tunnel.tunnel.Tunnel.check_registered",
    "بريم_تونيل_تونيل_تونيل_ريستارت": "prime_tunnel.tunnel.Tunnel.restart",
    "بريم_تونيل_تونيل_تونيل_ستاتوس": "prime_tunnel.tunnel.Tunnel.status",
    "بريم_تونيل_تونيل_تونيل_كيب_سيرفينج": "prime_tunnel.tunnel.Tunnel.keep_serving",
    "بريم_تونيل_فربك_فربك_اوتبوت": "prime_tunnel.frpc.FrpcOutput",
    "بريم_تونيل_فربك_فربك_اوتبوت_أسطر": "prime_tunnel.frpc.FrpcOutput.lines",
    "بريم_تونيل_فربك_فربك_اوتبوت_اربط": "prime_tunnel.frpc.FrpcOutput.join",
    "بريم_تونيل_فربك_فربك_شغّل_ليفيل": "prime_tunnel.frpc.frpc_run_level",
    "بريم_تونيل_فربك_فربك_يفينت": "prime_tunnel.frpc.FrpcEvent",
    "بريم_تونيل_فربك_فوروارد_ليفيل": "prime_tunnel.frpc.forward_level",
    "بريم_تونيل_فربك_فيلور_ميساج": "prime_tunnel.frpc.failure_message",
    "بريم_تونيل_فربك_كلاسيفي_سطر": "prime_tunnel.frpc.classify_line",
    "بريم_تونيل_كور_إعداد_إعداد": "prime_tunnel.core.config.Config",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت": "prime_tunnel.core.client.TunnelClient",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_أغلق": "prime_tunnel.core.client.TunnelClient.close",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_إنشاء_تونيل": "prime_tunnel.core.client.TunnelClient.create_tunnel",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_احذف_تونيل": "prime_tunnel.core.client.TunnelClient.delete_tunnel",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_بولك_احذف_تونيلس": "prime_tunnel.core.client.TunnelClient.bulk_delete_tunnels",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_جلب_تونيل": "prime_tunnel.core.client.TunnelClient.get_tunnel",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_قائمة_تونيلس": "prime_tunnel.core.client.TunnelClient.list_tunnels",
    "بريم_تونيل_كور_كلينت_تونيل_كلينت_قائمة_تونيلس_باج": "prime_tunnel.core.client.TunnelClient.list_tunnels_page",
    "بريم_تونيل_موديلس_تونيل_ستاتوس": "prime_tunnel.models.TunnelStatus",
    "بريم_تونيل_موديلس_تونيل_قائمة_باج": "prime_tunnel.models.TunnelListPage",
    "بريم_تونيل_موديلس_تونيل_معلومات": "prime_tunnel.models.TunnelInfo",
    "بريم_تونيل_يكسيبتيونس_بيناري_دونلود_خطأ": "prime_tunnel.exceptions.BinaryDownloadError",
    "بريم_تونيل_يكسيبتيونس_تونيل_اوث_خطأ": "prime_tunnel.exceptions.TunnelAuthError",
    "بريم_تونيل_يكسيبتيونس_تونيل_جون_خطأ": "prime_tunnel.exceptions.TunnelGoneError",
    "بريم_تونيل_يكسيبتيونس_تونيل_حد_ريتشيد_خطأ": "prime_tunnel.exceptions.TunnelLimitReachedError",
    "بريم_تونيل_يكسيبتيونس_تونيل_خطأ": "prime_tunnel.exceptions.TunnelError",
    "بريم_تونيل_يكسيبتيونس_تونيل_كونيكتيون_خطأ": "prime_tunnel.exceptions.TunnelConnectionError",
    "بريم_تونيل_يكسيبتيونس_تونيل_مهلة_خطأ": "prime_tunnel.exceptions.TunnelTimeoutError",
}

PRIME_TUNNEL_CONSTS = {
    "بريم_تونيل_بيناري_FRPC_فيرسيون": "prime_tunnel.binary.FRPC_VERSION",
    "بريم_تونيل_كور_إعداد_إعداد_افتراضي_BASE_URL": "prime_tunnel.core.config.Config.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['prime_tunnel', 'prime_tunnel.binary', 'prime_tunnel.core.client', 'prime_tunnel.core.config', 'prime_tunnel.exceptions', 'prime_tunnel.frpc', 'prime_tunnel.models', 'prime_tunnel.tunnel']
IMPORT_CHECK = r"(?<![\w.])(?:prime_tunnel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRIME_TUNNEL_HELP = [
    "# prime_tunnel - مكتبة prime_tunnel للغة APL",
]

_PRIME_TUNNEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prime_tunnel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRIME_TUNNEL_CONSTS:
        return PRIME_TUNNEL_CONSTS[word]
    if word in PRIME_TUNNEL_FUNCS:
        return PRIME_TUNNEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRIME_TUNNEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRIME_TUNNEL_TOKEN.sub(_prime_tunnel_replace, text)
