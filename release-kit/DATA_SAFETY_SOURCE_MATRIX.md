# Notification Control — inventario dei flussi dati da sorgente (P2)

**Autorità: SOURCE_ONLY_DATA_FLOW_INVENTORY, NON APPROVATO.** Riferimento immutabile: `riccardopinato/Notification-Control@0a0c46c0c283a10f25c3b603f0d9d5c2818f0f3f` (Play Kit v1). Non è Privacy Policy pubblicata, Data Safety depositato, traffico osservato, AAB esatto o prova che gli SDK non raccolgano dati.

Questa matrice prende in esame `README.md`, `PROJECT_RULES.txt`, `app/build.gradle.kts`, `app/src/main/AndroidManifest.xml`, `docs/RELEASE_CERTIFIED_QA.md`, `docs/STEP_27F_PLAY_INTERNAL_SETUP.md`. Il contenuto reale di DB, permessi merged, SDK transitivi, runtime/retention e dichiarazioni Play richiedono ulteriori prove.

| Dati / processo | Implementazione e fonte dichiarata | Elemento critico | Prova di chiusura mancante |
|---|---|---|---|
| Notifiche di app terze e messaggi | `NotificationCaptureService` + Room Vault, revisioni, FTS, eventi/Undo (README; PROJECT_RULES) | Testi, mittenti, ID app, timestamp, cronologia potenzialmente sensibile, anche di terze parti | Schema Room e retention reale per Free/Premium; verifica cancellazione, permessi e disclosure in-app sul dispositivo |
| Archiviazione WhatsApp e media | Flusso notification-first e SAF esplicito; recovery MediaStore largo in QA/debug solo secondo README | Files/media privati, potenziale accesso ampio, revoca permessi, dati sensibili | Codice variant release, merged manifest, flusso SAF, tests Android 14+ e policy di accesso foto |
| Backup manuale e Recovery Point | Backup/ripristino con SAF e metadata AES-GCM, sidecar privati (README) | Segreti, recupero, esportazione verso destinazioni scelte, retention di copie | Verifica end-to-end backup/export/restore/roll-back, encryption, formato, cancellazione e contesto di condivisione |
| Profilo Google opzionale | Credential Manager + Google ID e claim account/email, separato dal Vault (README, Gradle) | Identificatore account, token e possibili flussi verso servizi Google | Traffico/SDK reale, token lifecycle, se si creano account dell'app e obblighi di cancellazione web/in-app |
| Abbonamenti e diritti Premium | Play Billing KTX, monthly/annual; lifetime compatibilità opzionale (README, Gradle) | Token acquisto, ripristino, revoca/rimborso, QA entitlement | Test di acquisto/ripristino/revoca sull'app installata da Play; configurazione SKU effettiva nella Console |
| Alert e permessi | Camera/flash, overlay, notifica, WAKE_LOCK (AndroidManifest) | Permessi speciali, disclosure, LED/flash, efficacia quando negati | Permessi finali merged e test su Android/OEM; nessuna acquisizione foto implicata dal solo permesso CAMERA |
| Media e file | READ_MEDIA_IMAGES, READ_MEDIA_VISUAL_USER_SELECTED, READ_EXTERNAL_STORAGE fino ad API 32 (AndroidManifest) | Selezione parziale Android, storage di terzi e accessi non minimizzati | Verifica variant Release/QA, policy target SDK, richiesta contestuale e denied path |
| Conservazione e trasferimento OS | AndroidManifest `allowBackup=false`, `fullBackupContent=false`; Room Vault locale secondo README | Scope backup di SDK transitivi, dump/debug, dati esportati volontariamente | Controllo AAB e manifesto merged; test dati e retention; non inferire assenza di trasferimenti da `allowBackup=false` |
| Dipendenze transitivi e rete | Room, Credential Manager, Play Services Auth, Play Billing (Gradle) | Comportamenti SDK e trasferimenti non provati dal manifest sorgente | Gradle dependency report completo, Network Security Config, traffico con consenso e Data Safety aggiornato |

## Permission inventory nel Manifest sorgente

Sono dichiarati: `CAMERA`, `FLASHLIGHT`, `SYSTEM_ALERT_WINDOW`, `WAKE_LOCK`, `POST_NOTIFICATIONS`, `READ_MEDIA_IMAGES`, `READ_MEDIA_VISUAL_USER_SELECTED` e `READ_EXTERNAL_STORAGE` fino a API 32. Il listener usa `BIND_NOTIFICATION_LISTENER_SERVICE`. Il Manifest dichiara `allowBackup=false` e `usesCleartextTraffic=false`. Queste sono solo evidenze statiche; il manifest **merged** e le autorizzazioni realmente concesse sul device prevalgono.

Il Gradle su questo source SHA dichiara `compileSdk=36`, `targetSdk=36`, `com.riccardopinato.notificationcontrol`. Questa è compatibilità sintattica sorgente, non verifica del bundle pubblicabile o di gestione edge-to-edge.

## Azioni tecniche eseguibili via PR (non richiedono credenziali)

- [ ] Generare l'inventario versionato di SDK diretti/transitivi, permessi del merged release manifest e dichiarazioni build variant; bloccare broad MediaStore non autorizzato nel release candidate.
- [ ] Verificare retention/cleanup Room, dati di login, export e ripristino su test JVM/emulatore senza usare notifiche personali reali.
- [ ] Produrre screen/onboarding e disclosure contestuali su Notification Listener, media, overlay e backup, con testi multilingue basati sui dati verificati.
- [ ] Preparare la bozza Privacy Policy e Data Safety da sottoporre al titolare; non copiarla da un'altra app.
- [ ] Testare account deletion solo dopo aver stabilito se l'app crea o gestisce un account proprio oltre al profilo Google opzionale.

## Prove esterne e decisioni non delegabili

- [ ] Identità legale del publisher, contatto privacy/supporto e approvazione della Privacy Policy HTTPS.
- [ ] Confronto dati reali, SDK, retention e backend con la versione finale firmata; approvazione effettiva delle dichiarazioni Data Safety.
- [ ] Pixel/Samsung/Xiaomi reali, WhatsApp media consentita, notification listener special access, scoping foto, backup, cancellazione e overlay con screenshot/risultati su APK SHA esatto.
- [ ] Installazione reale da Play Internal Testing, Billing prodotti mensile/annuale e configurazione Google OAuth/signature SHA Play.
- [ ] Valutazione necessità del percorso pubblico di cancellazione account; approvazione owner della scheda e dei contenuti Play.

**Nessun gate chiuso.** `data_safety=NOT_VERIFIED`, `permission_disclosures=NOT_VERIFIED`, `privacy_public=NOT_VERIFIED`, `account_deletion=NOT_VERIFIED`, `billing_verification=NOT_VERIFIED`, `play_console=NOT_VERIFIED`.

Policy ufficiali per finalizzazione: https://support.google.com/googleplay/android-developer/answer/10144311 ; https://support.google.com/googleplay/android-developer/answer/13327111 .
