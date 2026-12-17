// License credential issuance for BRMO Nexus thin clients.
//
// After Stripe payment verification, /api/download issues a signed
// credential the buyer pastes into the app; the server-side engine
// service verifies it on every request. Format:
//   BRMO1.<base64url(payload JSON)>.<base64url(Ed25519 signature)>
// payload: { v: 1, sid: <Stripe checkout session id>, build, iat }
//
// Asymmetric signing: LICENSE_SIGNING_PRIVATE_KEY (Ed25519 PKCS8 DER,
// base64) lives only in this project's Vercel env — never in this
// (public) repo, never in any buyer download. The engine service
// holds only the matching public key, so it cannot forge licenses
// and its deployment needs no secret entry.
import { createPrivateKey, sign } from "node:crypto";

export function issueLicense(sessionId, buildId) {
  const privB64 = process.env.LICENSE_SIGNING_PRIVATE_KEY;
  if (!privB64) return null;
  const payload = Buffer.from(
    JSON.stringify({ v: 1, sid: sessionId, build: buildId, iat: Math.floor(Date.now() / 1000) }),
    "utf8",
  ).toString("base64url");
  const priv = createPrivateKey({
    key: Buffer.from(privB64, "base64"),
    format: "der",
    type: "pkcs8",
  });
  const sig = sign(null, Buffer.from(`BRMO1.${payload}`), priv).toString("base64url");
  return `BRMO1.${payload}.${sig}`;
}
