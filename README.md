# مكتبة prime_tunnel للغة APL

مكتبة prime_tunnel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `prime_tunnel`.

## التثبيت

```
عمار مكتبة تحميل prime_tunnel
```

أو من داخل مشروعك:

```apl
استورد prime_tunnel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `prime_tunnel`، فلازم تكون متسطبة:

```
pip install prime-tunnel
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 36، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريم_تونيل_بيناري_جلب_فربك_مسار` | `prime_tunnel.binary.get_frpc_path` | دالة |
| `بريم_تونيل_تونيل_تونيل` | `prime_tunnel.tunnel.Tunnel` | دالة |
| `بريم_تونيل_تونيل_تونيل_إيقاف` | `prime_tunnel.tunnel.Tunnel.stop` | دالة |
| `بريم_تونيل_تونيل_تونيل_بدء` | `prime_tunnel.tunnel.Tunnel.start` | دالة |
| `بريم_تونيل_تونيل_تونيل_تزامن_إيقاف` | `prime_tunnel.tunnel.Tunnel.sync_stop` | دالة |
| `بريم_تونيل_تونيل_تونيل_تشيك_ريجيستيريد` | `prime_tunnel.tunnel.Tunnel.check_registered` | دالة |
| `بريم_تونيل_تونيل_تونيل_ريستارت` | `prime_tunnel.tunnel.Tunnel.restart` | دالة |
| `بريم_تونيل_تونيل_تونيل_ستاتوس` | `prime_tunnel.tunnel.Tunnel.status` | دالة |
| `بريم_تونيل_تونيل_تونيل_كيب_سيرفينج` | `prime_tunnel.tunnel.Tunnel.keep_serving` | دالة |
| `بريم_تونيل_فربك_فربك_اوتبوت` | `prime_tunnel.frpc.FrpcOutput` | دالة |
| `بريم_تونيل_فربك_فربك_اوتبوت_أسطر` | `prime_tunnel.frpc.FrpcOutput.lines` | دالة |
| `بريم_تونيل_فربك_فربك_اوتبوت_اربط` | `prime_tunnel.frpc.FrpcOutput.join` | دالة |
| `بريم_تونيل_فربك_فربك_شغّل_ليفيل` | `prime_tunnel.frpc.frpc_run_level` | دالة |
| `بريم_تونيل_فربك_فربك_يفينت` | `prime_tunnel.frpc.FrpcEvent` | دالة |
| `بريم_تونيل_فربك_فوروارد_ليفيل` | `prime_tunnel.frpc.forward_level` | دالة |
| `بريم_تونيل_فربك_فيلور_ميساج` | `prime_tunnel.frpc.failure_message` | دالة |
| `بريم_تونيل_فربك_كلاسيفي_سطر` | `prime_tunnel.frpc.classify_line` | دالة |
| `بريم_تونيل_كور_إعداد_إعداد` | `prime_tunnel.core.config.Config` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت` | `prime_tunnel.core.client.TunnelClient` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_أغلق` | `prime_tunnel.core.client.TunnelClient.close` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_إنشاء_تونيل` | `prime_tunnel.core.client.TunnelClient.create_tunnel` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_احذف_تونيل` | `prime_tunnel.core.client.TunnelClient.delete_tunnel` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_بولك_احذف_تونيلس` | `prime_tunnel.core.client.TunnelClient.bulk_delete_tunnels` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_جلب_تونيل` | `prime_tunnel.core.client.TunnelClient.get_tunnel` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_قائمة_تونيلس` | `prime_tunnel.core.client.TunnelClient.list_tunnels` | دالة |
| `بريم_تونيل_كور_كلينت_تونيل_كلينت_قائمة_تونيلس_باج` | `prime_tunnel.core.client.TunnelClient.list_tunnels_page` | دالة |
| `بريم_تونيل_موديلس_تونيل_ستاتوس` | `prime_tunnel.models.TunnelStatus` | دالة |
| `بريم_تونيل_موديلس_تونيل_قائمة_باج` | `prime_tunnel.models.TunnelListPage` | دالة |
| `بريم_تونيل_موديلس_تونيل_معلومات` | `prime_tunnel.models.TunnelInfo` | دالة |
| `بريم_تونيل_يكسيبتيونس_بيناري_دونلود_خطأ` | `prime_tunnel.exceptions.BinaryDownloadError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_اوث_خطأ` | `prime_tunnel.exceptions.TunnelAuthError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_جون_خطأ` | `prime_tunnel.exceptions.TunnelGoneError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_حد_ريتشيد_خطأ` | `prime_tunnel.exceptions.TunnelLimitReachedError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_خطأ` | `prime_tunnel.exceptions.TunnelError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_كونيكتيون_خطأ` | `prime_tunnel.exceptions.TunnelConnectionError` | دالة |
| `بريم_تونيل_يكسيبتيونس_تونيل_مهلة_خطأ` | `prime_tunnel.exceptions.TunnelTimeoutError` | دالة |
| `بريم_تونيل_بيناري_FRPC_فيرسيون` | `prime_tunnel.binary.FRPC_VERSION` | ثابت |
| `بريم_تونيل_كور_إعداد_إعداد_افتراضي_BASE_URL` | `prime_tunnel.core.config.Config.DEFAULT_BASE_URL` | ثابت |
