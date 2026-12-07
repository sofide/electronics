# Experiment 020 — Peer presence

## Behavior

Each board sends a silent ESP-NOW probe at startup. The peer app replies with the probe's token. After a matching reply, the next probe is scheduled in ten minutes. If a reply is missing, the board retries five seconds after the first probe and shows `Sin red` after the second timeout. While the peer is unavailable, it probes every five seconds and clears the label after the next matching reply. A failed notice advances the next probe immediately if one is not already pending.

The label appears in cyan beside the peer's name. The latest received notice stays visible, and its age uses an abbreviated label while the status is shown. Presence updates repaint only the heading and do not trigger a full-screen alert.

## Reproduce

Update both boards using the [application update commands from experiment 019](019-failed-delivery-feedback.md#reproduce), then power-cycle both. The passive serial monitor should show `Peer online` on each board.

To test the short path, leave one board off and power-cycle the other. It should show `Sin red` after two missed probes. Restore power to the peer and watch the label disappear. To test the normal idle path, leave both online, then disconnect one and wait for the next scheduled probe and retry. For the send-triggered path, try to send a notice while the peer is off before that scheduled probe. The failure row appears and the earlier probe checks the peer.

## Validation

Host checks verified the ten-minute idle schedule, early probes after failed sends, the five-second retry, rejection of an old reply token, recovery, and the display header bounds.

Both boards were updated and verified by SHA-256. In the hardware test, one board was held in reset while the other booted. The running board reported offline after the startup probes. After the second board was released from reset, the first reported online about four seconds later and the second reported online as well. The ten-minute idle path was checked with a simulated clock. Visual confirmation of the status label remains pending.
