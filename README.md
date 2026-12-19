# ST Companion

![ST Companion](st_companion/icon.png)

The Home Assistant app runs the official SmartThings CLI, keeps the Samsung session in local app storage and polls the cloud for the devices you select. The [companion integration](https://github.com/andrzejmarek/ha-st-companion-integration) adds entities and controls to Home Assistant. Both parts support English and Polish.

## Install the app

Use Home Assistant OS with Supervisor on amd64 or aarch64. The app builds locally and needs internet access. Back up your installation before upgrading.

**Integration first (recommended).** Install the [integration](https://github.com/andrzejmarek/ha-st-companion-integration#installation) and choose **Connect automatically**. Supervisor adds the repository if needed, installs and starts the app, and pairs it locally. Continue with step 3 below.

**App first**

1. [Add the app repository](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https://github.com/andrzejmarek/ha-st-companion-addon) or open the Home Assistant app store, choose **Repositories** and paste `https://github.com/andrzejmarek/ha-st-companion-addon`.
2. Install **ST Companion**.
3. Start the app and open its web interface. A new installation opens the five-step wizard. Existing installations keep their settings and session. To reopen the wizard, choose **Settings → Run setup wizard**.
4. Choose **Connect to Samsung**. Sign in on Samsung’s website. After approval, copy the full return URL from the address bar into the app’s **Callback URL** field. Click **Finish sign-in** before the countdown ends. The official CLI uses a localhost redirect on the computer running the browser. A connection error on that page is expected when the CLI runs on a separate HA host. Treat the URL as a secret and use a trusted connection to Home Assistant.
5. The app fetches the device list. Select one or more devices, save the selection and review polling intervals and limits.
6. If needed, install the [integration via Marketplace or HACS](https://github.com/andrzejmarek/ha-st-companion-integration#installation). Accept the discovery prompt in **Devices & services** or add **ST Companion** manually. Choose **Connect automatically**. Check the connection, review the summary and choose **Finish**. The app waits for a recent local acknowledgement and device readings.

## Samsung account

Open **Settings → Samsung account** in the web interface to check the last successful operation, sign in again or sign out. A new sign-in is staged separately. The app replaces the previous session only after a successful listing that includes all selected devices. If a device was removed from your Samsung account, deselect it first. Signing out clears local CLI credentials and pauses monitoring and controls. It preserves device selections, cached data and Home Assistant pairing. It does not revoke access at Samsung or erase prior backups.

**Configuration** on the Home Assistant app page controls the normal CLI timeout (20–70 seconds, default 70), the sign-in window (2–10 minutes, default 10) and the log level (warning or info). Restart the app after changing these options. Device selection, polling intervals and daily limits are managed in the web interface.

## Pairing

Pairing connects Home Assistant to the app. Samsung sign-in is separate. Supervisor discovery advertises only the protocol version. Automatic setup sends a one-time ticket through Supervisor stdin, verifies an encrypted response and checks the signed snapshot before saving the key. It neither publishes keys in discovery nor opens host ports.

**Repair.** Open **Settings → Devices & services → ST Companion → Reconfigure** and choose **Connect automatically**. This also handles a missing or stopped app. A normal update preserves pairing. Removing the app can erase the Samsung session and device preferences.

**Manual fallback.** For older or locally installed apps, select **Use a code** in the integration. In the app, open **Settings → Home Assistant** or step 4, then choose **Generate code**. Paste it within five minutes. It works once. Keep codes and backups private.

## Operation

- **Settings → Panel → Language** offers Automatic, Polish and English. Automatic follows Home Assistant, then browser preferences, then English.
- Default polling intervals are 5 minutes idle, 60 seconds powered on, 30 seconds active and 15 seconds near completion. TV sensors default to 10 minutes and offline devices to 15 minutes.
- The daily CLI budget resets at midnight UTC. It defaults to 300 and accepts integers from 30, including values above 2,000. It covers both reads and commands. One invocation may generate multiple Samsung requests. Manual refresh respects cooldowns and budgets.
- During an active cycle the app estimates remaining minutes from the reported finish time. It keeps device-reported progress separate. Pausing suspends the countdown. A missed finish time does not imply completion.
- The app uses SmartThings cloud access. Account permissions, service limits and sign-in expiry still apply. The session can control devices. Restrict panel access to trusted users and review commands before confirming.
- Selected state and entity mappings in `/share` are visible to other apps with access to that directory. Signed snapshots and internal requests authenticate the local bridge. They do not encrypt shared data.

## Diagnostics

- **Synchronization** shows the last successful CLI read and the last Home Assistant acknowledgment. They can refer to different updates.
- **Median response time** counts successful CLI read batches and commands with a matching readback separately. Command timing includes queueing and verification. It cannot measure physical response time.
- The app retains up to 256 read samples for 24 hours and 100 command records for seven days, whichever limit is reached first. Retries update the same record. Legacy events without correlation IDs are excluded from statistics.
- These limits apply to app diagnostics. Supervisor logs, Home Assistant history and backups have separate retention settings.

## Development

Install `cryptography` in your test environment. Run `python3 -m unittest discover -s tests` and `node --test tests/*.test.mjs` from the repository root. The image builds the frontend using the npm lockfile. Adapted Home Assistant frontend components and theme are covered by the [Apache 2.0 license](st_companion/HA-LICENSE.md).

Independent community project. No affiliation with Samsung or the Home Assistant project.
