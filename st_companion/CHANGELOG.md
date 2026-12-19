## 0.7.1

- Localize laundry programs, cycle phases, oven modes, dishwasher programs and media states in Polish and English. Keep raw attributes and command payloads unchanged.
- Keep unknown program codes visible when no matching device table exists.

## 0.7.0

- Advertise ST Companion via Supervisor and support code-free pairing with integration 0.7.0. Manual codes remain available.
- Estimate remaining time from cycle completion and distinguish cycle duration from live progress.
- Show median times for successful reads and verified commands. Keep 256 read samples for up to 24 hours and 100 commands for up to seven days.
- Follow the Home Assistant or browser language, allow explicit language selection, and support daily budgets above 2,000.

## 0.6.2

- Guide new installations through Samsung sign-in, device discovery, synchronization, pairing and a verified summary.
- Manage the Samsung session in Settings. Failed or cancelled sign-in keeps the previous credentials. Local sign-out pauses polling and controls.
- Configure CLI timeout, sign-in duration and logging in the native Home Assistant app configuration. English and Polish are supported.

## 0.6.1

- Release pending local snapshot requests on integration reload. Older clients can still watch without an ID.
- Handle disconnected RPC, pairing and browser clients without a traceback, a second response or a command retry.

## 0.6.0

- Separate app repository and independent integration updates.
- Signed discovery for Home Assistant apps installed from a repository or locally.
- English and Polish panel, updated ST Companion branding and browser language preference.
- Pair or reconnect in the UI with a single-use code. No terminal required.
