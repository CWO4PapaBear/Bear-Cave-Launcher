# Area 52 — Shadowseer Featured Build Hotfix

The Shadowseer Featured build hotfix is live on Cloud.

**Close the game and use the launcher to update your client before reconnecting.** This release includes server mechanics and client tooltip/VERIFIED updates.

**Shadowseer mechanics**
Demonic Pact gives the player and demon the advertised 5% spell-damage bonus, while retaining and disclosing its lesser party/raid benefit. Darkness/Mindburn retains and discloses its 30% empowered Mind Blast damage bonus. Each Fear Ward cast prevents one Fear/Horror, then expires; its two caster uses and 20-second recharge remain.

**Pet and talent corrections**
Shadow Bite gains 15% damage per Shadow DoT applied by its owner, across all classes, including periodic Shadow drain damage. All Soothing Kiss ranks last 10 seconds. Shadow Reach includes Shadowburn while Dusk adds a cast time. Drain Soul's execute multiplier applies at or below 25% health: 3x against players and 4x against non-player targets.

**Verification and build progression**
All 92 entries in the reviewed Shadowseer scope completed offline engineering verification: 42 unchanged and 50 repaired. Revision 4 retains the original Featured choices and corrects three learning levels. Client delivery includes 324 qualified rank labels and 20 VERIFIED status updates; existing tester CERTIFIED records are preserved.

Additional repairs cover demon abilities/scaling, Fel Intelligence stacking, Seed of Corruption, Inner Focus, Soul Harvest, channels, targeting and restoration. No new tester gameplay certification is claimed.

The daily graphic includes Featured Build progress. Its build CERTIFIED count represents builds explicitly marked READY. Development and the shared local client were not updated by this Cloud release.

## Delivery and source

- [Tester launcher release](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-shadowseer-cloud-20261222-r2)
- [Server source review #141](https://github.com/CWO4PapaBear/azerothcore-wotlk-coa/pull/141)

Independent readbacks verify the active native binary, scoped SQL, Spell.dbc, status ledger, restored catalog worker, preserved configuration/database/auth services and unchanged shared client. The real launcher independently downloaded and verified the published archive and seven reviewed addon files (eight managed files total). The server was not activated again during publication-only recovery. The original server container remains retained for rollback.

The source PR remains a draft integration review, not a main merge. Exact-manifest publication recovery preserves the original immutable payload and journals. Native engine/storage/transport adapter limits remain documented; broader installed-client parity and new tester gameplay certification are not claimed. The launcher DLL is unchanged.
