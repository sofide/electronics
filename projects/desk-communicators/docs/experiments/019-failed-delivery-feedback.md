# Experiment 019 — Failed delivery feedback

## Goal

Make an unacknowledged send visible. The local row shows a light blue background with `No se pudo enviar` and the attempted notice. The incoming row keeps its latest received notice. A later acknowledged send replaces the failure with the usual green or red row.

## Reproduce

On both boards with the [autonomous app already installed](018-autonomous-startup.md), copy the updated application from the project directory. Substitute each confirmed serial port for `port`. The temporary upload lets you validate the new file before replacing the active one.

```sh
uv run --locked mpremote connect "$port" fs cp docs/experiments/scripts/direct_notices.py :direct_notices.new
uv run --locked mpremote connect "$port" exec "import os; os.rename('/direct_notices.new', '/direct_notices.py')"
```

Power-cycle both boards. Send a notice to populate the incoming row of the board you will leave on. Unplug the other board and attempt to send a different notice. The local row should show the failed attempt in blue and the incoming row should retain its previous notice. Plug the peer back in and send a fresh notice. The blue row should be replaced by the normal color for the acknowledged notice. Failed notices are not queued or resent automatically.

## Validation

Host layout checks passed for all four preset notices, including the failure label, attempt text, quiet age update colors, and the layout after a successful replacement.

The updated application matched the host SHA-256 on both boards. Both restarted successfully from their local filesystems. The physical unplug and retry check remains pending.
