import { BUILDS, PRICE_CENTS, siteOrigin } from "./_builds.js";

// POST /api/checkout  { build: "windows-setup" | ... }  (JSON or form-encoded)
// Creates a Stripe Checkout Session for one $99 build and redirects to Stripe.
export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).json({ error: "method_not_allowed" });
  const buildId = (req.body && req.body.build) || "";
  const build = BUILDS[buildId];
  if (!build) return res.status(400).json({ error: "unknown_build" });
  // Trim paste artifacts (whitespace/quotes) that make Stripe reject an
  // otherwise valid key as "Invalid API Key provided".
  const key = (process.env.STRIPE_SECRET_KEY || "").trim().replace(/^["']|["']$/g, "");
  if (!key) return res.status(503).json({ error: "payments_not_configured" });

  const origin = siteOrigin(req);
  const params = new URLSearchParams({
    mode: "payment",
    "line_items[0][quantity]": "1",
    "line_items[0][price_data][currency]": "usd",
    "line_items[0][price_data][unit_amount]": String(PRICE_CENTS),
    "line_items[0][price_data][product_data][name]": build.name,
    "line_items[0][price_data][product_data][description]":
      "Early-access thin-client software distributed directly by Axiom Zeta Innovations LLC. " +
      "Compression processing runs server-side; internet connection and included license key required. " +
      "Windows editions are not digitally signed; macOS editions are not notarized by Apple. " +
      `SHA-256: ${build.sha256}`,
    "metadata[build]": buildId,
    "payment_intent_data[metadata][build]": buildId,
    success_url: `${origin}/download.html?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${origin}/brmo-nexus.html#builds`,
  });
  const r = await fetch("https://api.stripe.com/v1/checkout/sessions", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/x-www-form-urlencoded" },
    body: params,
  });
  const session = await r.json().catch(() => ({}));
  if (!r.ok || !session.url) {
    const e = session.error || {};
    console.error("stripe checkout failed", r.status, e.type, e.code, e.message);
    return res.status(502).json({ error: "stripe_checkout_failed", stripe_error: e.code || e.type || null });
  }
  return res.redirect(303, session.url);
}
