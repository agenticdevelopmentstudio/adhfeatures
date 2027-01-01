
| Flag Key | Default | Description |
|----------|---------|-------------|
| `billing` | off until set (an ecosystem with no row reads `billingEnabled` false) | The per-ecosystem kill switch the Setup member writes through `setEcosystemFlag`; "Sell offers through Stripe and track who is paying." is the description stamped when its row is first created |

The package itself has no other flags. The flag is evaluated by the server, which the pane texts say is not exempted for platform admins.

