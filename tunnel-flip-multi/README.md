# Tunnel Flip: two-device version

Needs Python 3 on the runner's laptop. No packages, no internet.

## Run

```bash
python3 server.py
```

It prints two addresses:

- **Runner** (the laptop running the server): `http://localhost:8000/`, then choose **Two devices** (key `3`).
- **Dropper** (any other device on the same Wi-Fi or hotspot): the `http://<laptop-address>:8000/?role=drop` address. The same address is shown on the runner's lobby screen.

The dropper sees the tunnel live and drops blocks with keys `1` to `8` or by clicking the numbers.
Several dropper devices can join at once; they share the same three drops.

## Phone controller

With the server running, the menu on the runner's screen shows a QR code and a link to `pad.html`.
Open it on a phone that is on the same Wi-Fi or hotspot and pick a role:

- **Steer**: hold the left and right pads to rotate, tap the big button to flip. The same button starts a run and restarts after a crash. Works in every mode; the keyboard keeps working too.
- **Drop blocks**: eight buttons in a ring, matching the numbers around the tunnel. Works when the runner has chosen **Two devices**. Several phones can join and share the three drops.

Steering uses touch buttons, not tilt: phone browsers only allow motion sensors on https pages, and this server is plain http.

## If the dropper or phone cannot connect

- Both devices must be on the same network. Venue Wi-Fi often blocks device-to-device traffic: use a phone hotspot.
- Allow Python through the laptop's firewall when asked.
- If the printed address is wrong (laptop on several networks), use the laptop's Wi-Fi IP address instead.

## Other modes

Solo and Same keyboard work as before, with or without the server. Press `B` to switch the glow off on a slow machine.
