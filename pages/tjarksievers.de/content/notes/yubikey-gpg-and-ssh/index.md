+++
title = "Yubikey GPG and SSH"
url = "/notes/yubikey-gpg-and-ssh/"
categories = ["Instruction how I got things running"]
date = 2026-09-06
lastmod = 2026-09-06
+++
Last year I fought with my Yubikey to set up GPG keys for signing, encryption as well as authentication for ssh.
I used this [guide](https://github.com/drduh/YubiKey-Guide) and just wrote down all commands I used
Especially for things concerning safety of keys and edge cases,

Important! This is only possible on smart card enabled keys! Not on the blue security keys.

Set key stuff:
```
gpg —edit-card
```

Create main key (default value, 4096, no expire):
```
gpg —expert --full-generate-key
```

Create subkeys for S, A (expire after like a year or something):
```
gpg —expert --edit-key [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de)

addkey
```

Backup keys:
```
gpg --export --armor tjark.sievers@outlook.de > tjark.sievers@outlook.de.pub.asc
gpg --export-secret-keys --armor [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de) > tjark.sievers@outlook.de.priv.asc
gpg --export-secret-subkeys --armor [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de) > tjark.sievers@outlook.de.sub_priv.asc
gpg --export-ownertrust > ownertrust.txt
```

Create revocation cert:
```
gpg —output $GNUPGHOME/revoce.asc —gen-revoke [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de)
```

Export keys to yubikey
```
gpg —expert --edit-key [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de)
Key 1
Keytocard (for all keys)
```

Delete main key:
```
gpg —delete-secret-keys [tjark.sievers@outlook.de](mailto:tjark.sievers@outlook.de)
```

Reimport keys from yubikey
```
gpg —edit-card
Fetch
```

To restore backup:
Import keys from backup (need to delete before that?)
```
gpg --import tjark.sievers@outlook.de.pub.asc
gpg --import tjark.sievers@outlook.de.priv.asc
gpg --import tjark.sievers@outlook.de.sub_priv.asc
gpg --import-ownertrust ownertrust.txt
```

Export keys to yubikey backup

For expire/key-management:

Import private key from backup:
```
gpg --import tjark.sievers@outlook.de.priv.asc
gpg —edit-keys tjark.sievers@outlook.de
```

Then e.g. key 1, expire to set expiry date
Delete main key
Reimport keys from yubikey

To migrate to another PC: import public keys somehow, then fetch gpg -card-edit, fetch

Aktualisieren:

[https://debianforum.de/forum/viewtopic.php?t=176661](https://debianforum.de/forum/viewtopic.php?t=176661)

Wichtig: Master Key sollte nicht expiren, die subkeys aber schon

To sign commits

[https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key](https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key)