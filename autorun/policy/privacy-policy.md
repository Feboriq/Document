# AutoRun (오토런) Privacy Policy

[한국어 개인정보처리방침](privacy-policy.ko.md)

FEBORIQ · `com.feboriq.autorun` · Effective December 16, 2026

AutoRun asks Android to open apps you select, manually or when a rule matches. Rules can run in the background after startup, when charging starts or when a paired Bluetooth device connects. Android may delay or block a launch. AutoRun does not require an account.

## What AutoRun uses

| Information | Purpose and storage |
| --- | --- |
| Launchable apps | With your consent, AutoRun reads launcher labels, icons, package names and launch activities to show a searchable list. For selected apps it saves the package name and a fingerprint of the signing certificate to check the target before launch. |
| Paired Bluetooth devices | With separate consent and Bluetooth permission, AutoRun reads paired device names and addresses and receives pairing and connection events. It uses names for selection and addresses for matching. It stores a SHA-256 hash of a selected address with a random value unique to this installation. It keeps that value locally. The hash is a pseudonym. Raw addresses and device names are not saved in the rule settings. |
| Launch rules and device events | AutoRun checks startup and charging state. It saves enabled switches, triggers, order, delays, cooldowns, boot counters and recent request times to apply your choices and prevent duplicate requests. |

## Permissions and controls

Without app list consent, automatic launches stop. AutoRun stores both choices locally. In the app settings, withdraw Bluetooth consent alone or both consents. Saved rules can resume if you consent again. On Android 12 or later, allow **Nearby devices** to use Bluetooth rules. Older versions use the Android Bluetooth permission. You can decline and still use charging and startup rules. On supported devices, revoke permission in **Settings → Apps → AutoRun → Permissions**. Turning off a rule or revoking access stops that feature but can leave settings in place.

## Protection and sharing

AutoRun keeps settings in private Android app storage and disables app backup. It does not send these records off your device, sell them or use advertising or analytics services. It asks Android to launch the chosen app without attaching your app list, Bluetooth details or rules. Each app you open handles its own data under its own policy.

## Delete your data

When you uninstall a selected app and AutoRun detects this, it deletes the saved rule and request time for that app. Other settings can remain until changed or cleared. To erase all rules, device keys, timing records and preferences, open **Android Settings → Apps → AutoRun → Storage & cache → Clear storage** or uninstall AutoRun. This does not uninstall your selected apps or unpair Bluetooth devices.

## Younger users

AutoRun is intended for people aged 13 and over. If you share a device, remember that a launch rule may open another app where other people can see it. Review your rules with a trusted adult if you need help.

## Versions with optional developer support

Versions without the support feature do not perform these billing checks. In versions with this feature, opening or returning to the settings screen may connect to Google Play to check product prices and unfinished purchases, even if you do not open the support dialog.

The support module processes product IDs, prices, purchase status and purchase tokens. It sends tokens for approved purchases to Google Play to finish processing. Pending purchases wait for approval. Failed processing may be retried later. Google Play handles payment details. The app does not receive your card number or password. FEBORIQ does not keep a separate purchase ledger.

Support is an optional one-time in-app purchase with no benefits. Minors should check with a parent or guardian before buying. Removing the app does not cancel payments or delete Google Play order history. To request a refund, use your Google Play order history or contact us below.

## Privacy questions

Contact FEBORIQ at [kjuns1@naver.com](mailto:kjuns1@naver.com) and mention AutoRun. If you email us, we receive your email address and the details you choose to include. We use them to answer your request. Please omit sensitive information.
