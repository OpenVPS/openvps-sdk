# OpenVPS API — مرجع سريع / Quick reference

المصدر الرسمي / official source: <https://docs.openvps.dev>

- عنوان الإنتاج الأساسي / base URL: `https://api.openvps.dev/v1`
- المصادقة / auth: أنشئ مفتاح API من صفحة الملف الشخصي وأرسله في ترويسة
  `Authorization: Bearer YOUR_API_KEY`
- الـ API لا يفعّل CORS افتراضيًا — استخدمه من خادمك فقط / server-side only.

## المسارات / Endpoints

| Method | Path | الصلاحية المطلوبة / Required scope | الوصف |
|---|---|---|---|
| GET | `/v1/me` | `profile:read` | بيانات الحساب الحالي / current account |
| GET | `/v1/profile` | `profile:read` | الملف الشخصي / profile |
| PATCH | `/v1/profile` | `profile:write` | تعديل الملف الشخصي / update profile |
| GET | `/v1/services` | `services:read` | قائمة الخدمات / list services |
| GET | `/v1/invoices` | `invoices:read` | قائمة الفواتير / list invoices |
| GET | `/v1/domains` | `domains:read` | قائمة النطاقات / list domains |

## القوائم / Pagination

مسارات القوائم تقبل `limit` و`offset`، مثل `?limit=20&offset=0`.
الافتراضي `limit=50`، والحد الأقصى `100`.

## تعديل الملف الشخصي / Updating the profile

أرسل `PATCH /v1/profile` مع `Content-Type: application/json`.
الحقول المدعومة / supported fields:
`name`, `phone`, `account_type`, `company_name`, `job_title`, `website`, `country`, `bio`

```bash
curl -X PATCH https://api.openvps.dev/v1/profile \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"name":"الاسم الجديد"}'
```

## الأخطاء / Errors

الاستجابة عند الفشل JSON تحتوي / error responses are JSON with:

- `error.code`
- `error.message`
- `error.request_id`

تحقق من صلاحية المفتاح وصلاحياته، وأن المسار يبدأ بـ `/v1`.

## غير موثّق بعد / Not yet documented

مسارات إنشاء السيرفرات وإعادة التشغيل والسناب شوت غير موجودة في التوثيق العام حتى الآن.
Server create / reboot / snapshot endpoints are not part of the public docs yet.
