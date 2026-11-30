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

## If the dropper cannot connect

- Both devices must be on the same network. Venue Wi-Fi often blocks device-to-device traffic: use a phone hotspot.
- Allow Python through the laptop's firewall when asked.
- If the printed address is wrong (laptop on several networks), use the laptop's Wi-Fi IP address instead.

## Other modes

Solo and Same keyboard work as before, with or without the server. Press `B` to switch the glow off on a slow machine.
