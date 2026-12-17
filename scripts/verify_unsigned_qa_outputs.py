#!/usr/bin/env python3
"""Reject signed or malformed release outputs in unsigned Certified QA."""
import re
import subprocess
import sys
import zipfile

SIGNATURE = re.compile(r"META-INF/(?:[^/]+\.(?:SF|RSA|DSA|EC)|SIG-[^/]+)", re.I)

def require_jar_unsigned(bundle):
    with zipfile.ZipFile(bundle) as z:
        names = z.namelist()
        if ("BundleConfig.pb" not in names or
                "base/manifest/AndroidManifest.xml" not in names):
            raise ValueError("Missing canonical bundle contents")
        if any(SIGNATURE.fullmatch(name) for name in names):
            raise ValueError("Signed AAB payload not allowed in Certified QA")

def require_apk_unsigned(apk, apksigner):
    with zipfile.ZipFile(apk) as z:
        if "AndroidManifest.xml" not in z.namelist():
            raise ValueError("Missing APK manifest")
        if any(SIGNATURE.fullmatch(name) for name in z.namelist()):
            raise ValueError("Signed APK payload not allowed in Certified QA")
    result = subprocess.run([apksigner, "verify", "--verbose", apk],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, timeout=30, check=False)
    # Accept only Android's known refusal for an APK with no signature. An
    # expired, tampered, malformed or partially signed APK is not unsigned QA.
    summary = result.stdout.splitlines()
    if (result.returncode != 1 or not any(
            line.strip() == "ERROR: Missing META-INF/MANIFEST.MF" for line in summary)):
        raise ValueError("APK is signed or expected unsigned result was not proven")
    if any(line.startswith("ERROR:") and line.strip() !=
           "ERROR: Missing META-INF/MANIFEST.MF" for line in summary):
        raise ValueError("Unexpected APK signature verification error")

def main(argv):
    if len(argv) != 4:
        raise SystemExit("Expected APK, AAB and Android SDK apksigner paths")
    try:
        require_apk_unsigned(argv[1], argv[3])
        require_jar_unsigned(argv[2])
    except (OSError, ValueError, zipfile.BadZipFile, subprocess.TimeoutExpired) as exc:
        raise SystemExit(f"Certified QA output rejected: {exc}") from None
    print("Release-format APK/AAB verified as unsigned QA only")

if __name__ == "__main__":
    main(sys.argv)
