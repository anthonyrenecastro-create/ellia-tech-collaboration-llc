// BRMO Nexus v0.1.0 early-access builds — single source of truth for sales backend.
export const BUILDS = {
  "windows-setup": {
    name: "BRMO Nexus v0.1.0 — Windows x64 Installer",
    file: "BRMO-Nexus-0.1.0-Windows-x64-Setup.exe",
    pathname: "builds/v0.1.0-thin/BRMO-Nexus-0.1.0-Windows-x64-Setup.exe",
    size: 121488362,
    sha256: "dbc0aa0604511f1ade473860a8be98cda170a95807f49778d83c554c9a231ead",
  },
  "windows-portable": {
    name: "BRMO Nexus v0.1.0 — Windows x64 Portable",
    file: "BRMO-Nexus-0.1.0-Windows-x64-Portable.exe",
    pathname: "builds/v0.1.0-thin/BRMO-Nexus-0.1.0-Windows-x64-Portable.exe",
    size: 110511555,
    sha256: "377c830ef515d44f67f4280f47b62d61a2c6219191e38e09e9e69f431ee7e063",
  },
  "macos-arm64": {
    name: "BRMO Nexus v0.1.0 — macOS Apple Silicon",
    file: "BRMO-Nexus-0.1.0-macOS-arm64.dmg",
    pathname: "builds/v0.1.0-thin/BRMO-Nexus-0.1.0-macOS-arm64.dmg",
    size: 120890058,
    sha256: "b1ca838edfb777fb2649813211cbe18f90e7204df2d081be4f9c7d531b43a231",
  },
  "macos-x64": {
    name: "BRMO Nexus v0.1.0 — macOS Intel",
    file: "BRMO-Nexus-0.1.0-macOS-x64.dmg",
    pathname: "builds/v0.1.0-thin/BRMO-Nexus-0.1.0-macOS-x64.dmg",
    size: 125016608,
    sha256: "d45b290976dc5837818d2702ed62fb24fca7cb29ae2a809cffdd4804bae05261",
  },
};
export const PRICE_CENTS = 9900;
export function siteOrigin(req) {
  const host = req.headers["x-forwarded-host"] || req.headers.host;
  const proto = req.headers["x-forwarded-proto"] || "https";
  return `${proto}://${host}`;
}
