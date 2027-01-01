
| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | A site's own host mounts its model at `/<workspace>` and, for the workspace-less entry every cross-site link names, at `/home`; the hub mounts the same model at `/<workspace>/<siteId>`. Below the workspace the grammar is the feature's own: a placeholder site, and `shipr`, accept nothing; `storage` accepts a member and an entity (two segments, the first naming a real member); `billing` accepts a member and, under `stripe`, `offers` and `payers` only, an entity; `integrations` accepts a destination and an optional config id; `orgs` accepts an organization slug and a topic with a tail; `notebook` and `docs` accept a category chain and an open note behind a separator; `gamification` accepts the ecosystems grammar (product, topic, leaf, entity); `research` on a site host puts the list at `/<workspace>/home` and the editor at `/<workspace>/edit`, and on a host whose base is the feature root puts the list at the base and an open paper at `/<base>/<docId>` |

