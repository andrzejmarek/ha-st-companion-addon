# ST Companion

![ST Companion](st_companion/icon.png)

The Home Assistant app runs the official SmartThings CLI, keeps the Samsung session in local app storage and polls the cloud for the devices you select. The [companion integration](https://github.com/andrzejmarek/ha-st-companion-integration) adds entities and controls to Home Assistant. Both parts support English and Polish.

## Install the app

Use Home Assistant OS with Supervisor on amd64 or aarch64. The app builds locally and needs internet access. Back up your installation before upgrading.

1. [Add the app repository](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https://github.com/andrzejmarek/ha-st-companion-addon) or open the Home Assistant app store, choose **Repositories** and paste `https://github.com/andrzejmarek/ha-st-companion-addon`.
2. Install **ST Companion**.
3. Start the app and open its web interface.
4. Open the app and choose **Device selection → Fetch devices**. Follow the Samsung sign-in link. Paste the complete localhost return URL only into the app's sign-in form within ten minutes, even if the browser reports that localhost cannot be reached. Treat that URL as a secret.
5. Select devices, save, then install the [integration via Marketplace or HACS](https://github.com/andrzejmarek/ha-st-companion-integration#installation). Choose optional attributes from each device page.

## Pairing

Open **Settings → Pair with Home Assistant** in the app. Choose **Generate code** and copy the code into the ST Companion integration setup in Home Assistant. The code works once and expires in five minutes. Generating another code invalidates the previous one. Only generate a code when the integration asks for one.

To reconnect, open **Settings → Devices & services → ST Companion**, open the menu for the existing entry and choose **Reconfigure**. Generate a fresh code in the app. This preserves entity IDs and the Samsung session. Normal updates do not require pairing again. Keep codes and backups private.

## Operation

- The panel follows Home Assistant's language and theme. Use **Settings** to override the language in the current browser.
- Default polling intervals are 5 minutes idle, 60 seconds powered on, 30 seconds active and 15 seconds near completion. TV sensors default to 10 minutes and offline devices to 15 minutes.
- The daily budget of 300 CLI invocations resets at midnight UTC. It is an app setting. One invocation may generate multiple Samsung requests. Manual refresh respects cooldowns and budgets.
- The app uses SmartThings cloud access. Account permissions, service limits and sign-in expiry still apply. The session can control devices. Restrict panel access to trusted users and review commands before confirming.
- Selected state and entity mappings in `/share` are visible to other apps with access to that directory. Signed snapshots and internal requests authenticate the local bridge. They do not encrypt shared data.

## Development

Install `cryptography` in your test environment. Run `python3 -m unittest discover -s tests` and `node --test tests/*.test.mjs` from the repository root. The image builds the frontend using the npm lockfile. Adapted Home Assistant frontend components and theme are covered by the [Apache 2.0 license](st_companion/HA-LICENSE.md).

Independent community project. No affiliation with Samsung or the Home Assistant project.
