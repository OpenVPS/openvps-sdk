# openvps-sdk

مكتبات عميل مفتوحة المصدر لواجهة [OpenVPS API](https://docs.openvps.dev) الموثّقة — JavaScript (Node.js 18+) وPython 3، بدون أي اعتماديات خارجية.

Official open-source client libraries for the documented [OpenVPS API](https://docs.openvps.dev) — JavaScript (Node.js 18+) and Python 3, zero dependencies.

## الإعداد / Setup

أنشئ مفتاح API من صفحة الملف الشخصي في حسابك على OpenVPS، واحفظه في متغير بيئة:

Create an API key from your OpenVPS profile page and keep it in an environment variable:

```bash
export OPENVPS_API_KEY="مفتاحك هنا"
```

> لا تضع المفتاح في تطبيق أو صفحة متاحة للزوار — الـ API لا يفعّل CORS افتراضيًا.
> Never expose the key in client-side code; the API does not enable CORS by default.

## JavaScript

```js
import { OpenVPS } from "./js/openvps.js";

const client = new OpenVPS(process.env.OPENVPS_API_KEY);

console.log(await client.me());
console.log(await client.listServices({ limit: 20, offset: 0 }));
await client.updateProfile({ name: "اسم جديد" });
```

## Python

```python
from python.openvps import OpenVPS

client = OpenVPS()  # reads OPENVPS_API_KEY

print(client.me())
print(client.list_services(limit=20, offset=0))
client.update_profile(name="اسم جديد")
```

## المسارات المغطاة / Covered endpoints

| الدالة | المسار | الصلاحية |
|---|---|---|
| `me()` | `GET /v1/me` | `profile:read` |
| `getProfile()` | `GET /v1/profile` | `profile:read` |
| `updateProfile(data)` | `PATCH /v1/profile` | `profile:write` |
| `listServices({limit, offset})` | `GET /v1/services` | `services:read` |
| `listInvoices({limit, offset})` | `GET /v1/invoices` | `invoices:read` |
| `listDomains({limit, offset})` | `GET /v1/domains` | `domains:read` |

مرجع كامل: [docs/api.md](docs/api.md) — Full reference: [docs/api.md](docs/api.md).

**TODO:** مسارات إنشاء وإدارة السيرفرات (create/reboot/snapshot) غير موثّقة في الـ API العام حتى الآن — ستُضاف فور توثيقها.
Server management endpoints are not documented in the public API yet; they will be added once documented.

## الرخصة / License

[MIT](LICENSE)
