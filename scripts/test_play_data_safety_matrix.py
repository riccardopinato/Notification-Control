"""P2 Data Safety inventory checks source tokens and preserves release authority."""
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class NotificationP2InventoryTests(unittest.TestCase):
    def test_inventory_path_and_unverified_sensitive_gates(self):
        manifest=json.loads((ROOT/"release-kit/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["documents"]["data_inventory"], "release-kit/DATA_SAFETY_SOURCE_MATRIX.md")
        self.assertEqual(manifest["app"]["application_id"], "com.riccardopinato.notificationcontrol")
        for gate in ("data_safety","permission_disclosures","privacy_public","account_deletion","billing_verification","play_console"):
            self.assertEqual(manifest["gates"][gate]["status"],"NOT_VERIFIED")
            self.assertEqual(manifest["gates"][gate]["evidence"],[])
        self.assertIsNone(manifest["links"]["privacy_policy"])

    def test_manifest_declared_sensitive_permission_list_is_not_omitted(self):
        xml=(ROOT/"app/src/main/AndroidManifest.xml").read_text(encoding="utf-8")
        inventory=(ROOT/"release-kit/DATA_SAFETY_SOURCE_MATRIX.md").read_text(encoding="utf-8")
        for permission in ("CAMERA","SYSTEM_ALERT_WINDOW","WAKE_LOCK","POST_NOTIFICATIONS",
                           "READ_MEDIA_IMAGES","READ_MEDIA_VISUAL_USER_SELECTED",
                           "READ_EXTERNAL_STORAGE","BIND_NOTIFICATION_LISTENER_SERVICE"):
            self.assertIn(permission,xml)
            self.assertIn(permission,inventory)
        self.assertIn("SOURCE_ONLY_DATA_FLOW_INVENTORY",inventory)
        self.assertIn("Nessun gate chiuso",inventory)
        self.assertIn('android:allowBackup="false"',xml)

    def test_dependencies_in_scope_are_in_actual_source(self):
        build=(ROOT/"app/build.gradle.kts").read_text(encoding="utf-8")
        for dep in ("libs.androidx.room.runtime","libs.billing.ktx",
                    "libs.androidx.credentials","libs.androidx.credentials.play.services.auth"):
            self.assertIn(dep,build)


if __name__=="__main__":
    unittest.main()
