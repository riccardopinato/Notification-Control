# Notification Control — gap Android e Play per release finale

**SOURCE_ONLY_RELEASE_GAPS**, fonte `riccardopinato/Notification-Control@ce9dd3e25d8d2cc63132b0dac1f27b41eae966cb`, package storico `com.riccardopinato.notificationcontrol`. Nessuna firma o test fisico certificati.

- [ ] Android Gradle targetSdk=36, compileSdk=36; confermare il risultato su AAB firmato e l'identity lock della release candidata.
- [ ] La sorgente dichiara MEDIASTORE_RECOVERY_ENABLED=true come default: verificare che la variante pubblica disabiliti rigorosamente il broad recovery e usi SAF nei flussi concessi.
- [ ] NotificationListenerService cattura dati di terzi e potenzialmente sensibili; collaudare informativa, consenso/accesso/revoca, backup e retention.
- [ ] Google Account opzionale via Credential Manager + Play Billing subscription: controllare account deletion e revoche/restore/rimborsi Premium.
- [ ] Verificare overlay, READ_MEDIA_* e Camera permission per accessi effettivi nel merged manifest, restrizioni Play e modalità QA non pubblicate.
- [ ] Firmare una sola volta l'AAB esatto in pipeline con test di restore/sicurezza e hash validato; non confondere AppLab emulator PASS con device QA.

- [ ] Esatto AAB firmato: package, versionCode, targetSdk, merged manifest, certificate, SHA-256 e CI/provenienza; Play Internal se autorizzato.
- [ ] Collaudi su dispositivo Android con installazione, upgrade in-place, process death, backup, permessi negati/revocati e flussi privacy.
- [ ] Privacy HTTPS/app, Data Safety veritiera, target audience, tester, immagini originali e supporto reale approvati dal titolare.
