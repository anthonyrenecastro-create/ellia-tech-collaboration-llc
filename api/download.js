import { BUILDS, PRICE_CENTS } from "./_builds.js";
import { issueLicense } from "./_license.js";
import { issueSignedToken, presignUrl } from "@vercel/blob";

// GET /api/download?session_id=cs_...           -> 302 to short-lived signed Blob URL
// GET /api/download?session_id=cs_...&format=json -> { url, file, sha256, size }
// Access rule: the Stripe Checkout Session must be paid, for $99 USD, with a
// known build in metadata. The signed URL is scoped to that build only.
// No webhook needed: entitlement is verified against Stripe at download time,
// so refunds/chargebacks after purchase stop future downloads automatically
// only insofar as Stripe reports the session; see report caveat.
export default async function handler(req, res) {
  if (req.method !== "GET") return res.status(405).json({ error: "method_not_allowed" });
  // Trim paste artifacts (whitespace/quotes) that make Stripe reject an
  // otherwise valid key as "Invalid API Key provided".
  const key = (process.env.STRIPE_SECRET_KEY || "").trim().replace(/^["']|["']$/g, "");
  if (!key) return res.status(503).json({ error: "payments_not_configured" });
  const sessionId = String(req.query.session_id || "");
  if (!/^cs_[A-Za-z0-9_]+$/.test(sessionId)) return res.status(400).json({ error: "invalid_session" });

  const r = await fetch(`https://api.stripe.com/v1/checkout/sessions/${sessionId}`, {
    headers: { Authorization: `Bearer ${key}` },
  });
  const session = await r.json().catch(() => ({}));
  if (!r.ok) return res.status(404).json({ error: "session_not_found" });
  const buildId = session.metadata && session.metadata.build;
  const build = BUILDS[buildId];
  if (!build) return res.status(403).json({ error: "no_build_entitlement" });
  if (session.payment_status !== "paid") return res.status(402).json({ error: "not_paid" });
  if (session.amount_total !== PRICE_CENTS || session.currency !== "usd") {
    return res.status(403).json({ error: "amount_mismatch" });
  }
  const validUntil = Date.now() + 2 * 60 * 60 * 1000; // 2 hours
  const token = await issueSignedToken({
    pathname: build.pathname, operations: ["get"], validUntil,
  });
  const { presignedUrl } = await presignUrl(token, {
    pathname: build.pathname, operation: "get", access: "private", validUntil,
  });
  if (req.query.format === "json") {
    const licenseKey = issueLicense(sessionId, buildId);
    return res.status(200).json({ url: presignedUrl, file: build.file, sha256: build.sha256, size: build.size, licenseKey, license_key: licenseKey });
  }
  return res.redirect(302, presignedUrl);
}
