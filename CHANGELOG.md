# Changelog

All notable changes to this project are documented here.

## [Unreleased]

### Added
- Backend: every ATM use (withdrawal, balance inquiry and failed attempt) is now
  recorded in a `transactions` table and exposed via `GET /api/transactions`.
  The card admin web app shows them in a new **Transacciones** panel.
- Backend: a background job restores every card's balance to its
  `default_balance` at midnight (`00:00`) each day, logging a `daily_reset`
  entry per card.
- Frontend: the Admin menu has a **HORARIO PANTALLA / SCREEN SCHEDULE** screen to
  set the daily time the display turns on and off (`HH:MM`); stored in
  `settings.txt` as `screen_on_time` / `screen_off_time` (empty = disabled).
- Backend: each card now has a `default_balance` field — the original/seed
  balance. A new `POST /api/cards/{card_number}/reset` endpoint restores a
  card's balance to its default. The card admin web app shows a "Default"
  column and a "Reset" button per card.
- Backend: the card admin web page now lists the connected frontend(s) —
  hostname + IP (`GET /api/clients`); the frontend sends its real IP and
  hostname via `X-Frontend-IP` / `X-Frontend-Host` headers so they show
  correctly even when the traffic is NAT'd.
- Frontend: the Admin menu now shows this frontend's own IP and hostname
  (e.g. `IP Frontend: orangepizero3 (100.65.4.2)`), read directly from the
  OS network interface (`ip -4 -o addr show`) each time the menu is opened.
- Frontend: Admin menu has a "RESET SALDOS" button that resets all card
  balances to their default values via `POST /api/cards/{card_number}/reset`.
- Frontend: Admin menu has a "SILENCIO" (Mute) button that mutes all sound —
  both app-level (skips every `.play()` call, including the bill-counting
  sound) and hardware-level (`amixer` sets the DAC volume to 0). The setting
  persists across reboots.
- Frontend: Admin menu has a "RESOLUCIÓN" button that cycles between
  resolution presets (1024×600, 1920×1080). The choice is saved to
  `settings.txt` and applied on next reboot (`start_atm.sh` sets HDMI mode,
  Kivy scales the UI proportionally via a `scale_factor`). Only resolutions
  the connected display actually supports are offered (verified via `xrandr`);
  if the saved resolution is unsupported, `start_atm.sh` safely falls back to
  1024×600 so the screen never gets stuck blank.
- Frontend: Admin menu has a "MARCO" (Frame) button that opens a frame-adjustment
  screen. The physical frame/bezel covers the screen edges; the safe-area margins
  (`safe_left/top/right/bottom` in `settings.txt`) define the visible region. The
  UI is mapped onto that rectangle per axis (`app.sx` / `app.sy`, text uses
  `min(sx, sy)`), so a margin only cuts its own edge and the canvas, text,
  buttons and cards always move together. Nudges are applied live in 10 px steps,
  clamped to a 480x280 minimum visible area, and persist across restarts. See
  `docs/FRAME_ADJUST.md`.
- Frontend: tap the header clock 5 times to turn the display off immediately
  (any touch wakes it).
- Frontend: the card carousel is now loaded from the backend
  (`GET /api/cards`) and auto-refreshes every 15 s, so cards added, removed or
  edited in the backend appear without restarting the ATM app.
- Backend: card-management REST API (`GET/POST/PUT/DELETE /api/cards`) plus a
  small built-in web app at `/` to add, edit and remove cards. The SQLite
  database is now persistent (seeded only when empty).
- Frontend: continuous backend keep-alive. A background thread polls the core
  (`GET /docs`) every 5 s and toggles a full-screen, interaction-blocking
  overlay that reads "Out of Service" / "Fuera de Servicio" while the backend is
  unreachable; it clears automatically as soon as connectivity is restored.
- `docs/DEPLOYMENT.md`: full procedure for syncing changes to the frontend
  (Orange Pi `192.168.210.8`) and backend (Docker container `192.168.241.11`),
  with verification and troubleshooting.
- `docs/FRAME_ADJUST.md`: how the bezel/safe-area calibration works (geometry,
  per-axis mapping, internals, how to verify a calibration, troubleshooting);
  the README now documents every `settings.txt` key and admin-menu action, and
  CONTRIBUTING the KV scaling rules.

### Changed
- Frontend: frame margins now affect **only their own edge**. The 1024x600
  design is mapped onto the visible rectangle **per axis** (`sx = safe_w/1024`,
  `sy = safe_h/600`) instead of being uniformly scaled and centered, so a left
  margin no longer creates extra top/bottom bands (and a top margin no longer
  creates left/right bands). Fixed widths/heights in the KV use `app.sx` /
  `app.sy`; text, radii and spacing keep using `app.scale` (= `min(sx, sy)`) so
  they stay proportional.
- Frontend: the "Fuera de Servicio" / "Out of Service" overlay now steps aside
  for the screensaver — the screensaver still runs while out of service, and
  the message reappears as soon as the screensaver is dismissed.
- Frontend: the out-of-service overlay keeps the header (FortiBank logo)
  visible and steps aside on the admin screens, so the secret admin menu stays
  reachable while the backend is down.
- Frontend: the out-of-service overlay is now a solid, fully-opaque blue
  (with the FortiBank logo redrawn on top) instead of the translucent red.
- Backend: serialize all SQLite access behind a module-level `threading.Lock`
  (`db_lock`) so the funds check + withdrawal are atomic under FastAPI's
  threadpool (no lost updates / double-spends under concurrent requests).
- Frontend: card brand logos (`visa.png` / `mastercard.png`) are now resolved
  against `FRONTEND_DIR` instead of the current working directory.
- Frontend: the admin **TEST** connectivity check now sends a real `POST`
  (harmless `amount=0` probe) instead of a `GET`, so it exercises the endpoint
  and no longer treats a `405` as "reachable".
- Backend image builds on `python:3.12-slim` (was `3.11`) to match the
  README/CI (Python 3.12).
- `frontend/requirements.txt`: pinned `requests`' transitive deps
  (`certifi`, `charset-normalizer`, `idna`, `urllib3`) for reproducible installs.
- Stripped UTF-8 BOMs from all text files (Markdown, Python, shell, systemd
  units, YAML).

### Fixed
- Frontend: **frame adjustment (MARCO): the blue canvas no longer drifts away from
  the text when a margin is set.** Real root cause: the screen background was
  drawn in the screen's own canvas with absolute coordinates
  (`Rectangle(pos: self.pos)`). A `Screen` is a `RelativeLayout`, which lays its
  children out at `(0, 0)` and translates its canvas by **+self.pos**, so the
  background was rendered at *twice* the offset (with `safe_left=40` the blue
  area started at x=80 while the text started at 40 — invisible with all margins
  at 0, which is why RESETEAR looked fine and any "Izq −" did not). All screen
  backgrounds (every `ScreenBase` plus the screensaver) now use relative
  coordinates `(0, 0)` and only bind their size.
- Frontend: **frame adjustment now moves and scales the whole UI, not just the
  blue canvas.** Two further root causes:
  1. the KV sizes/fonts were written with helper calls (`app.s(N)` /
     `app.sfont(N)`); Kivy evaluates a kv expression once and only rebinds
     *properties*, so a method call kept the 1024x600 design values forever and
     the text/buttons never shrank with the safe area. Every fixed size/font is
     now a reactive binding (`app.sx` / `app.sy` for widths/heights,
     `app.scale` for text, radii and spacing).
  2. the safe area only resized the `ScreenManager`; screens with fixed-size
     content (pin, menu, amount, result, admin screens) overflowed the smaller
     rectangle whenever the frame margins grew, painting text/buttons over the
     black bezel. All screens are scale-aware now and the visible screen is
     re-laid out explicitly after every geometry change.
- Frontend: the card insertion/ejection animation, the screensaver decorations
  (logo, hint, banknotes) and the out-of-service overlay text/logo now follow
  the safe area instead of using absolute 1024x600 coordinates; the floating
  banknotes bounce inside the visible area (they used to drift over the bezel).
- Frontend: the dispensing bill images scale with the safe area (were 364x155).
- Frontend: frame margins are clamped so the visible area can never become
  smaller than 480x280 (nudging further is ignored) — a tiny/empty safe area
  used to collapse the entire UI.
- Frontend: the Frame screen (`framecfg`) is treated as an admin screen (the
  out-of-service overlay steps aside) and is entered through `go_to()`.
- Frontend: `"Dinero entregado"` is now translated (`res_delivered`) instead of
  being hardcoded in `main.py`.
- Frontend: waking from screen-off (DPMS standby) no longer dismisses the
  screensaver in the same tap — the wake tap only wakes the display, so the
  screensaver keeps animating and the next tap dismisses it (fixes the frozen
  screensaver and tapping the hidden screen behind it).
- Frontend: screen-off (5-tap clock and the idle timeout) now uses DPMS standby
  (backlight off, screen dark) and any touch wakes it.
- Corrected the admin menu label "SALTOPANTALLAS" → "SALVAPANTALLAS".
- `backend/install.sh`: the BOM before `#!/usr/bin/env bash` broke direct
  execution; the shebang is now clean.
- Docs: corrected the Portainer stack guide (`backend/README.md`,
  `deploy/README.md`) to match `deploy/backend/fortibank-stack.yml` (prebuilt
  `fortibank-backend:latest` image; removed the stale "no image build" and
  `/opt/prod/...:/app` volume claims).
- Docs: fixed the broken `deploy/frontend/README.md` link in `docs/README.md`.

### Security
- `backend/main.py`: replaced bare `except:` clauses with `except Exception:`
  so `KeyboardInterrupt` / `SystemExit` are no longer swallowed.

## [1.0.0] - 2026-11-22

### Added
- ATM kiosk UI (card carousel, PIN, menu, amount, processing, dispensing, result)
- Secret admin menu (5 taps on the logo, PIN-protected)
- Spanish / English UI with timezone switch (Mexico City / Miami)
- Backend IP configuration with an on-screen numeric keypad and TEST connectivity
- Screensaver with configurable idle timeout and DPMS display-off
- `settings.txt` persistence for all settings
- Packaged `backend/` (FastAPI core) with install script and systemd unit
- Deployment docs for Orange Pi Zero 3 (systemd, HDMI audio fix)
