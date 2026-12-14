# Family Emergency Information (FEI) — initial prototype

Static bilingual emergency portal and local encryption studio. No real records are included.

Enable GitHub Pages from main / root in Settings > Pages. Download a trusted copy of admin.html, admin.js, crypto.js and style.css and serve locally (e.g. python3 -m http.server 8000 --bind 127.0.0.1). Open http://localhost:8000/admin.html. Generate an encrypted record and upload only its JSON into records/. Encode the displayed private URL into a QR using an offline generator; print the PIN separately. Never commit the QR, link, PIN, plaintext, or credentials. The physical card must work without this site.

AES-GCM 256, random 128-bit QR secret, PBKDF2 SHA-256 600000 iterations, fresh salt and IV. The QR fragment is not sent in HTTP requests. Anyone with the card can decrypt; a PIN alone cannot protect a record. Git history retains ciphertext, and deleting a record does not revoke previously copied data. A compromised hosting account or script could intercept credentials. Minimize data, avoid unnecessary medical or address details, and test with fictional data first.

Prototype limitations: no integrated QR generation, card printing, encrypted master backup, additional languages, or independent security audit. Test actual phones and contact methods before travel. Do not rely on this system as the sole means of contacting family.
