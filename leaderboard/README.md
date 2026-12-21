# Connecting the HUD

Astra uses the existing MkElite leaderboard service. Keep the current service, database and driver verification configuration in place. No backend deployment or data migration is needed for the visual update.

Set `LEADERBOARD_URL` in the HUD's CSP script section to the endpoint already configured for the server. Leave it empty to disable online leaderboards. The HUD strips trailing slashes.

Use the Timing tab to control score submissions and reminders. Press the leaderboard shortcut (default L) to cycle through the views available on the current server.
