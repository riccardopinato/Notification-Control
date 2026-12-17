# Notification Control — Google Play App Factory compliance handoff

PDF checklist 09/12/2026 sections 1–12. Snapshot 3a38648f730fff591a85e48b5f4757073adc4663. **SOURCE INVENTORY / ZERO VERIFIED PASS.**

## Priorità specifiche
- [ ] NotificationListenerService e archivio di notifiche/messaggi: contenuti di terzi e potenziali dati estremamente sensibili; inventario locale, consenso chiaro, minimi permessi e retention.
- [ ] WhatsApp/media recovery e accesso ai file: mantenere SAF per il rilascio, non promuovere gli accessi ampi QA in produzione senza approvazione.
- [ ] Google Credential Manager opzionale: distinguere profilo Google dall'account creato; verificare la cancellazione account e indirizzo web se necessario.
- [ ] Abbonamenti Play mensile/annuale e lifetime eventuale: piano base, acquisto/ripristino/revoca, percorso Free senza Pro finto.
- [ ] Uso di overlay/notification/biometria: disclosure esplicite; verificare le autorizzazioni e il comportamento quando negate.

## Standard comune per app monetizzabili
- [ ] Identità legale Play, merchant/pagamenti, VAT/fisco/partita IVA da verificare con professionista; status trader e supporto.
- [ ] Package stabile, versione/certificato/AAB SHA, target SDK/API 36 quando applicabile, eventuale closed testing 12 tester/14 giorni.
- [ ] Merged manifest e dependency inventory, diritti dati, SDK terzi, network e backup; non dichiarare raccolta zero da fonte parziale.
- [ ] Privacy Policy HTTPS pubblica, accessibile in-app, Data Safety nel portale e gestione cancellazione/portabilità dove dovute.
- [ ] Ads/UMP/Billing/FGS/dichiarazioni permessi solo se presenti e verificati su AAB reale.
- [ ] Scheda titolo/descrizioni, screenshot da app reale, icona 512x512, feature graphic 1024x500, diritti commerciali.
- [ ] Device QA, install da Play, revisori e supporto post-release; autorizzazione esplicita dell'owner prima del rilascio.

Flag provvisori: {"accounts":true,"ads":false,"in_app_purchases":true,"cloud_sync":false,"foreground_service":false,"sensitive_permissions":true}. Link legali null; nessun PASS.

## P2 — matrice dei flussi sensibili (10/12/2026)

Aggiunto `release-kit/DATA_SAFETY_SOURCE_MATRIX.md`: inventario source-only di notifiche di terzi, Room Vault, media WhatsApp/SAF, backup, Google ID e Play Billing, con permissions e prove mancanti per ogni flusso. Il manifest punta al documento ma il gate Data Safety resta **NOT_VERIFIED**; il testo non è una informativa legale o un'esportazione della Console e non implica assenza di raccolta dati esterna.

## Custodia artefatti e identità commerciale

Certified QA è **sempre unsigned**: non ricostruisce keystore, verifica gli
output di release come non firmati e conserva pubblicamente solo evidenze e
report, non APK/AAB. Le vecchie prove ottenute con firma upload valgono solo
per il proprio RC immutabile. Non rieseguire workflow su commit storici per
questo intervento. Il workflow commerciale esistente resta manuale e fuori
autorizzazione: prima di un suo futuro dispatch verificare separatamente
autorizzazione, custodia privata dell'AAB e controllo degli artifact. Non
considerare privato un archivio su questo repository pubblico.
