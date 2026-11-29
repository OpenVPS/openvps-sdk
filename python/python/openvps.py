"""
openvps.py — عميل Python لواجهة OpenVPS API الموثّقة.
Python client for the documented OpenVPS API (https://docs.openvps.dev).
Python 3.9+، بدون اعتماديات / zero dependencies (stdlib only).
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_BASE_URL = "https://api.openvps.dev/v1"

# الحقول المدعومة في تعديل الملف الشخصي / supported profile fields
PROFILE_FIELDS = (
    "name", "phone", "account_type", "company_name",
    "job_title", "website", "country", "bio",
)


class OpenVPSError(Exception):
    """خطأ من الـ API / API error. يحمل code و message و request_id."""

    def __init__(self, code, message, request_id=None):
        super().__init__(f"{code}: {message}")
        self.code = code
        self.request_id = request_id


class OpenVPS:
    """OpenVPS API client.

    client = OpenVPS()                 # يقرأ OPENVPS_API_KEY من البيئة
    client = OpenVPS(api_key="...")    # أو مرّر المفتاح مباشرة
    """

    def __init__(self, api_key=None, base_url=DEFAULT_BASE_URL):
        self.api_key = api_key or os.environ.get("OPENVPS_API_KEY")
        if not self.api_key:
            raise ValueError("API key is required (set OPENVPS_API_KEY)")
        self.base_url = base_url.rstrip("/")

    def _request(self, method, path, params=None, body=None):
        url = f"{self.base_url}{path}"
        if params:
            url += "?" + urllib.parse.urlencode(
                {k: v for k, v in params.items() if v is not None}
            )
        req = urllib.request.Request(
            url,
            method=method,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            data=json.dumps(body).encode() if body is not None else None,
        )
        try:
            with urllib.request.urlopen(req) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            try:
                err = json.load(e).get("error", {})
            except json.JSONDecodeError:
                err = {}
            raise OpenVPSError(
                err.get("code", e.code),
                err.get("message", e.reason),
                err.get("request_id"),
            ) from None

    def me(self):
        """بيانات حسابك الحالي / current account — GET /v1/me (profile:read)."""
        return self._request("GET", "/me")

    def get_profile(self):
        """عرض الملف الشخصي / profile — GET /v1/profile (profile:read)."""
        return self._request("GET", "/profile")

    def update_profile(self, **fields):
        """تعديل الملف الشخصي / update profile — PATCH /v1/profile (profile:write).

        الحقول: name, phone, account_type, company_name, job_title, website, country, bio
        """
        unknown = set(fields) - set(PROFILE_FIELDS)
        if unknown:
            raise ValueError(f"حقول غير مدعومة / unsupported fields: {sorted(unknown)}")
        return self._request("PATCH", "/profile", body=fields)

    def list_services(self, limit=50, offset=0):
        """قائمة الخدمات / list services — GET /v1/services (services:read)."""
        return self._request("GET", "/services", params={"limit": limit, "offset": offset})

    def list_invoices(self, limit=50, offset=0):
        """قائمة الفواتير / list invoices — GET /v1/invoices (invoices:read)."""
        return self._request("GET", "/invoices", params={"limit": limit, "offset": offset})

    def list_domains(self, limit=50, offset=0):
        """قائمة النطاقات / list domains — GET /v1/domains (domains:read)."""
        return self._request("GET", "/domains", params={"limit": limit, "offset": offset})
