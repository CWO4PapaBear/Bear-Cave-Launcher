# Area 52 Cloud patch notes — December 27–31, 2026

This is the consolidated changelog since the [December 27 Gutripper patch notes](https://discord.com/channels/1312920749866090628/1551651626719248514/1586767110963470469).

**Cloud update | December 27–31**
Close the game and update through the Bear Cave Launcher before reconnecting.

**Demoniac and Warlock**
• Demoniac's 68 recommended components passed engineering verification. Dark Apotheosis, demon talents, threat, armor, Soul Link, Soulwell, Immolate and granted abilities repaired. Arcane Fortitude adds 30% cloth armor during Mana-Forged Barrier; the damage penalty remains. Fixed Demonic Resilience login disconnects and rankless Fel Armor.
• Demonic Knowledge's 5/10/15% spell damage scales with the summoned demon's Stamina + Intellect and restores after mounting/dismissal.
• Perilous Pain preserves normal Searing Pain damage, high threat and mobile casting; removed the inaccurate PvP bonus line. Unbounded Drain Life affects up to five frontal enemies, healing for 75% of damage dealt. Demonic Rage empowers Dark Apotheosis's existing 20-rage single-target Shadow Cleave; standard Metamorphosis retains the three-target version. All three Epics and granted tooltips VERIFIED.

**Evoker**
• Verified 79 selected build components. Restored Evoker/Frost Evoked, related procs, Brain Freeze, Chilling/Burning and Leftovers effects and buff duration. Fixed Mystic Enchant collection access and Featured save validation for Evoker, Frosty Frost Frostbolt and Leftovers.
• Ignite, Deep Freeze, Combustion, Brain Freeze, Frostfire Bolt interactions, Empowering Frostbolt, Playing with Fire and tooltips repaired; Arcane Missiles now triggers Netherwind Presence. Cryotherapy healing, Fireball movement, empowered Frostbolt spiral and GM projectile previews corrected.
• Corrected Permafrost/Arcane Empowerment rank order and build editor rank display.

**Thunderpaw and Bloodborne Horror**
• Devastating Pound grants with Devastate; Bear Form compatibility restored. Thunder Hide retaliates against the attacker, at most once every three seconds. 
• Blood Bolt costs 3% base mana; Hemorrhagic Burst, Blood Transfusion and Clotting Grip cost 2%; Sanguine Bond remains passive. Burst autocast checks its actual area and applies a bleed. Clotting Grip reaches 15 yards, with blood impact and barrier visuals during its two-second stun.

**General and world**
• Rapid Stride is permanently granted silently at level 1 in General: 25% speed for 12 seconds, no AE or Rarity Gems, preserving action buttons. Bots dynamically match requested faction/role. Fixed repeated spell learning and enchant restoration at login, and saving Featured summaries.
• Coldridge Crash Site mines have staggered spawning, flashing/shaking and an 8–10s safe period. Blast deals 15% base health, +15 percentage points per stack up to 90%; Embedded Shrapnel bleeds 1% per stack every 3s for 15s. Effective healing clears the bleed.
• Equipment Manager supports editing saved sets, including drag/drop and ignored slots.

**Wardrobe, mounts and previews**
• Astral Wardrobe names/previews fixed. Flying School Broom is a ground mount; picker and icon corrected. Added Duality and restored Rootbound teaching, display, saddle and item text; Luna icon, Vanity names and mount search fixed.
• Black Cat is an Evoker Imp appearance (3,500 Bazaar Tokens); fixed preview/icon and scene placement. Known filter and Vanity collection scanning improved. Storm Giant and Tempest Revenant preview size/placement adjusted.

Updated VERIFIED labels and granted-ability certification entries throughout. Please continue gameplay testing and report spell ranks/IDs and what happened. 

## Additional mechanical detail

### Demoniac and Warlock
- Dark Apotheosis now restores its owner-scoped ability grants, armor, threat, damage and form interactions. Enslave Demon, Soul Link, Demonic Embrace, Master Demonologist, Demonic Resilience, Demonic Aegis, Blessed Weapons, Metamorphosis, Improved Immolate, Ritual of Souls and Echoed Incinerate were repaired during build verification. Flame Surge is excluded from Echoed Incinerate. The test build's engineering status does not mark it READY automatically.
- Arcane Fortitude retains 50/100/150% of Intellect as armor, doubled during the barrier. Its capstone applies 30% cloth armor during Mana-Forged Barrier, which continues to impose the 30% damage penalty.
- Perilous Pain uses all ten appropriate ranks, with a 25-yard range, ordinary damage coefficients, inherited 2x threat and completed-cast Dark Apotheosis interactions. It can be cast while moving.
- Unbounded Drain Life uses all nine appropriate ranks, a 20-yard frontal cone with up to five hostile targets, and 75% of inflicted damage as leech before healing modifiers. Its channel does not spend the existing cast-time-only Dark Apotheosis Cleave charge.
- Demonic Rage grants a 30-second window and a 30-second Bloodrage cooldown reduction. Physical damage taken is reduced by 10% against monsters and 5% against players/player-controlled enemies. Empowered Dark Apotheosis Shadow Cleave retains its 20-rage cost, single-target damage and core interactions while its cooldown is removed. Pyroclasmic Rage grants the next qualifying direct Fire or Shadow spell a 10% PvE or 5% PvP bonus for 10 seconds; the triggering cleave cannot consume its own charge. In regular Metamorphosis the three-target cleave remains available.

### Evoker and leveling
- Ignite tooltip now reflects 8/16/24/32/40% of the triggering critical hit. Frostfire Bolt benefits remain in Permafrost and Chilled to the Bone. Brain Freeze bonus against players is capped at 10%. Empowering Frostbolt triggers on a completed cast even on a miss; Playing with Fire applies its PvP reduction, cooldown exclusions and per-cooldown counters; Combustion adds critical multiplier percentage points. Existing Lunar Guidance and Winter's Chill mechanics have corrected wording.
- Frostbolt builds Evoker stacks and spends up to five existing Frost Evoked stacks for 4% cast-time reduction per stack; damaging Mage casts consume available Evoker stacks. The December 30 hotfix restored the previously verified Evoker functionality, Leftovers connectivity and Brain Freeze damage routing, corrected saved Permafrost/Arcane Empowerment rank order, and displays the actual stored ranks even when the character has not learned them.
- Corrected ordinary and GM automatic access, collection and Featured Enchant validation for the Evoker, Leftovers and Frosty Frost Frostbolt enchants. Arcane Missiles again activates Netherwind Presence. Cryotherapy healing can occur at impact and subsequent ticks; even positive low-damage triggers receive the minimum healing pulse. Improved Frostbolt projectile visuals use a tight spiral.

### World, interface and cosmetics
- Proximity Bombs in Coldridge are harmless during the randomized 8–10-second arming period and flash/shake; the later timing repair staggers their spawning. Damage reaches the entire knockback area. Bystanders receive the basic hit; the triggering survivor gains Embedded Shrapnel. Stacks refresh, with a maximum of five. A heal that actually restores health stops the separate bleed while stacks remain.
- Equipment Manager: select a set, left-click or drag to modify gear, right-click a slot to include or ignore it, then Save and confirm.
- Moonkin Astral Form and Astral Visage both preview in the Wardrobe and Astral Visage has its correct title. Witch Apprentice's Flying School Broom travels on the ground; its tooltip and Featured editor picker reflect that. Duality's dedicated display/model registration, riding appearance and custom effects were iteratively corrected, with its final custom display ID retained. Rootbound Beast items teach their matching mounts, use animated saddle attachments, and have updated descriptions and original model bindings. Restored names for 56 archetype bundles, 20 appearances and two mounts; Luna/Broom icons and mount search corrected.
- Black Cat is in Wardrobe → Incarnations → Summoned Imp and available in Vanity for 3,500 Bazaar Tokens. The Evoker character-creation preview, model placement and item icon were repaired. Known checks ownership for each matching item before paging and repeated collection scans were reduced. Storm Giant's current preview is 125% size; the Tempest Revenant companion is enlarged 25% and placed closer beside the character. Gameplay size is unchanged.

## Client release history

- [area52-bloodborne-mana-cloud-20261227](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-bloodborne-mana-cloud-20261227)
- [area52-clotting-grip-cloud-20261227](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-clotting-grip-cloud-20261227)
- [area52-grip-shield-cloud-20261227](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-grip-shield-cloud-20261227)
- [area52-grip-range-cloud-20261227](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-grip-range-cloud-20261227)
- [area52-astral-ui-20261227](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-astral-ui-20261227)
- [area52-school-broom-20261228](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-school-broom-20261228)
- [area52-rapid-stride-cloud-20261228](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-rapid-stride-cloud-20261228)
- [area52-broom-picker-20261228](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-broom-picker-20261228)
- [area52-general-stride-20261228](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-general-stride-20261228)
- [area52-coldridge-mines-20261228](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-coldridge-mines-20261228)
- [area52-coldridge-pulse-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-coldridge-pulse-20261229)
- [area52-evoker-coldridge-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-evoker-coldridge-20261229)
- [area52-coldridge-flashloop-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-coldridge-flashloop-20261229)
- [area52-coldridge-spawnpulse-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-coldridge-spawnpulse-20261229)
- [area52-equipment-manager-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-equipment-manager-20261229)
- [area52-vanity-mounts-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-vanity-mounts-20261229)
- [area52-demonic-knowledge-full-cloud-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-demonic-knowledge-full-cloud-20261229)
- [area52-duality-evoker-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-evoker-20261229)
- [area52-duality-visibility-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-visibility-20261229)
- [area52-duality-display-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-display-20261229)
- [area52-duality-registration-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-registration-20261229)
- [area52-duality-rootbound-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-rootbound-20261229)
- [area52-mount-bindings-20261229](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-mount-bindings-20261229)
- [area52-duality-control-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-control-20261230)
- [area52-duality-rider-126633](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-duality-rider-126633)
- [area52-demoniac-cloud-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-demoniac-cloud-20261230)
- [area52-frost-projectiles-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-frost-projectiles-20261230)
- [area52-evoker-regression-cloud-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-evoker-regression-cloud-20261230)
- [area52-architect-ranks-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-architect-ranks-20261230)
- [area52-vanity-known-20261230](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-vanity-known-20261230)
- [area52-black-cat-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-black-cat-20261231)
- [area52-black-cat-preview-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-black-cat-preview-20261231)
- [area52-black-cat-scene-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-black-cat-scene-20261231)
- [area52-evoker-vanity-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-evoker-vanity-20261231)
- [area52-storm-preview-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-storm-preview-20261231)
- [area52-storm-framing-20261231](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-storm-framing-20261231)
- [Demoniac Epic Mystic Enchants](https://github.com/CWO4PapaBear/Area52-FreePick-Client/releases/tag/area52-demoniac-epics-cloud-20261231)

## Making Progress

The four-row graphic is based on the active Cloud catalog and tester certification records as of December 31. Rapid Stride is now a permanent General ability; its retired Character Advancement entry no longer counts toward the established Ability catalog total. Its previous tester certification remains recorded. This accounts for the reduction of one in the Ability total and Certified count. Featured and READY builds are counted independently.

![Making Progress](progress.png)

## Deployment coverage

All 42 completed Cloud deployment steps and 37 launcher releases since the prior Discord post are represented above, including successive fixes consolidated by their resulting behavior.
