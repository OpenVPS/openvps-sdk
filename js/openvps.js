/**
 * openvps.js — عميل JavaScript لواجهة OpenVPS API الموثّقة.
 * JavaScript client for the documented OpenVPS API (https://docs.openvps.dev).
 * Node.js 18+ (fetch مدمج / built-in fetch). بدون اعتماديات / zero dependencies.
 */

const DEFAULT_BASE_URL = "https://api.openvps.dev/v1";

export class OpenVPSError extends Error {
  constructor(code, message, requestId) {
    super(`${code}: ${message}`);
    this.name = "OpenVPSError";
    this.code = code;
    this.requestId = requestId;
  }
}

export class OpenVPS {
  /**
   * @param {string} apiKey مفتاح الـ API من صفحة الملف الشخصي / API key from your profile page
   * @param {{baseURL?: string}} [options]
   */
  constructor(apiKey, options = {}) {
    if (!apiKey) throw new Error("API key is required (OPENVPS_API_KEY)");
    this.apiKey = apiKey;
    this.baseURL = options.baseURL || DEFAULT_BASE_URL;
  }

  async #request(method, path, { params, body } = {}) {
    const url = new URL(`${this.baseURL}${path}`);
    for (const [k, v] of Object.entries(params || {})) {
      if (v !== undefined && v !== null) url.searchParams.set(k, v);
    }
    const response = await fetch(url, {
      method,
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        "Content-Type": "application/json",
        Accept: "application/json",
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const result = await response.json().catch(() => ({}));
    if (!response.ok) {
      const err = result.error || {};
      throw new OpenVPSError(err.code || response.status, err.message || response.statusText, err.request_id);
    }
    return result;
  }

  /** بيانات حسابك الحالي / current account — GET /v1/me (profile:read) */
  me() {
    return this.#request("GET", "/me");
  }

  /** عرض الملف الشخصي / profile — GET /v1/profile (profile:read) */
  getProfile() {
    return this.#request("GET", "/profile");
  }

  /**
   * تعديل الملف الشخصي / update profile — PATCH /v1/profile (profile:write)
   * الحقول المدعومة / supported fields:
   * name, phone, account_type, company_name, job_title, website, country, bio
   */
  updateProfile(fields) {
    return this.#request("PATCH", "/profile", { body: fields });
  }

  /** قائمة الخدمات / list services — GET /v1/services (services:read) */
  listServices({ limit = 50, offset = 0 } = {}) {
    return this.#request("GET", "/services", { params: { limit, offset } });
  }

  /** قائمة الفواتير / list invoices — GET /v1/invoices (invoices:read) */
  listInvoices({ limit = 50, offset = 0 } = {}) {
    return this.#request("GET", "/invoices", { params: { limit, offset } });
  }

  /** قائمة النطاقات / list domains — GET /v1/domains (domains:read) */
  listDomains({ limit = 50, offset = 0 } = {}) {
    return this.#request("GET", "/domains", { params: { limit, offset } });
  }
}

export default OpenVPS;
