# Last Call Canteen

**7 Days to Die** · v1.0.0-beta.1 · Experimental prerelease

Cook six two-serving meals at a campfire with a pot. Turn crops and pantry finds into shared food, water, healing and stamina.

[**Download Last-Call-Canteen-v1.0.0-beta.1.zip**](https://github.com/malibuworkcrew/7-Days-to-Die-Last-Call-Canteen/releases/download/v1.0.0-beta.1/Last-Call-Canteen-v1.0.0-beta.1.zip) · [Release notes and SHA-256](https://github.com/malibuworkcrew/7-Days-to-Die-Last-Call-Canteen/releases/tag/v1.0.0-beta.1) · [All versions](https://github.com/malibuworkcrew/7-Days-to-Die-Last-Call-Canteen/releases) · [Report a problem](https://github.com/malibuworkcrew/7-Days-to-Die-Last-Call-Canteen/issues/new/choose)

## First steps

Put a cooking pot and fuel on a campfire, search for Canteen and cook Dawn Patrol Hash. Split the stack and hand the other serving to your partner.

## How it plays

Every pot makes two portions by default. Each row lists the base effect of one serving. Ingredients use the game item IDs for precise identification.

| Menu | Meal | Ingredients per batch | Food | Water | Health | Stamina |
|---|---|---|---:|---:|---:|---:|
| Breakfast | Dawn Patrol Hash | 3 foodEgg, 2 foodCropPotato, 1 foodGrilledMeat, 1 drinkJarBoiledWater | 42 | 10 | 12 | 15 |
| Breakfast | Blacktop Berry Cakes | 3 foodCornMeal, 1 foodEgg, 4 foodCropBlueberries, 1 drinkJarCoffee | 36 | 18 | 6 | 24 |
| Pantry | Dockside Chowder | 1 foodCanSalmon, 1 foodCanStock, 2 foodCropPotato, 1 foodCropCorn | 52 | 26 | 20 | 12 |
| Pantry | Rail Yard Chili | 1 foodCanChili, 1 foodCanBeef, 1 foodCornBread, 2 foodCropMushrooms | 58 | 10 | 24 | 16 |
| Harvest | Moonrise Hotpot | 1 foodCropPumpkin, 3 foodCropCorn, 2 foodCropMushrooms, 1 drinkJarRedTea | 50 | 32 | 15 | 20 |
| Harvest | Last Bell Supper | 2 foodGrilledMeat, 1 foodCanPeas, 3 foodCropPotato, 1 foodHoney, 1 drinkJarBoiledWater | 75 | 24 | 30 | 30 |

Disabling a menu removes its recipes but keeps the item definitions so existing stacks can still be eaten. Higher portions give more servings for the same ingredients.

## Before installing

- **Game and loader** — V3.5.0 b16, Steam build 27246757. Use the [game’s own mod support](https://7daystodie.com/) through 7 Days to Die XML modlets. No additional loader required.
- **Setup** — Python 3.10 or newer with the standard library. Windows setup can offer a per-user Python installation. [Get Python](https://www.python.org/downloads/).
- **Saves** — Designed for existing worlds. Finish queued recipes and consume or discard custom food from players, containers and vehicles before uninstalling. Keep a pre-mod save.
- **Multiplayer** — Install the same settings and build on the server and each client. For a dedicated server select its active 7DaysToDie data folder. Network play is untested.
- **Compatibility** — Recipes are available without new books. Meals apply to the eater only. No empty jar is returned. Standard food processing and perks can change the numbers. Custom food overhauls, renamed ingredients or replaced buff processing can interfere.

## Install and remove

Run the game once and close it. Download the named ZIP under **Assets** and choose **Extract All** outside the game. To verify it on Windows compare `Get-FileHash ".\Last-Call-Canteen-v1.0.0-beta.1.zip" -Algorithm SHA256` with the accompanying .sha256 file.

**Windows** — Double-click `Install.cmd`. If prompted, select the active 7DaysToDie user data folder. Look under `%APPDATA%/7DaysToDie`. The destination within that folder is `Mods/MWCLastCallCanteen`. To choose manually, drag the folder onto the launcher. Enable the mod in game where required.

**Linux and macOS** — Linux and macOS paths are experimental. From the extracted folder use `sh ./Install.sh` and `sh ./Uninstall.sh`. For an explicit location use `sh ./Install.sh "/path/to/target"` and `sh ./Uninstall.sh "/path/to/target"`. Typical native targets are `$HOME/.local/share/7DaysToDie` on Linux and `$HOME/Library/Application Support/7DaysToDie` on macOS. Check the folder actually in use. For Proton, point the installer at the steamapps/compatdata/251570/pfx/drive_c/users/steamuser/AppData/Roaming/7DaysToDie in the active Steam library. Use the corresponding uninstall command with the same target. Customized libraries may need manual selection.

**Remove** — Close the game and run `.\Uninstall.cmd` in PowerShell or `sh ./Uninstall.sh` in a Unix terminal. Settings are kept. To remove the saved settings as well, use `.\Uninstall.cmd --purge-config` or `sh ./Uninstall.sh --purge-config`. Disable the entry in the game’s Mods menu if needed. Removing a mod does not undo changes to a save.

**Upgrade** — Extract a new release separately and run its installer on the same target. It verifies the old files, backs up managed replacements in `.mod-backups` and reuses saved settings. Unrecognized copies or changed files are left in place for manual review. Keep the extracted release for uninstalling.

## Settings

Before first install edit `config/settings.json`. After installation use `~/.game-mod-settings/mwc-canteen/settings.json` in your home folder. Save changes and run the installer again with the game closed. To select the shipped settings explicitly run `.\Install.cmd --config ".\config\settings.json"` or `sh ./Install.sh --config ./config/settings.json`. Use lowercase `true` and `false` without quotes. Keep at least one source of gameplay enabled.

| Setting | Default | Allowed | Effect |
|---|---|---|---|
| `breakfast` | `true` | true / false | Make the two breakfast recipes craftable. |
| `pantry` | `true` | true / false | Make the two pantry recipes craftable. |
| `harvest` | `true` | true / false | Make the two harvest recipes craftable. |
| `portions` | `2` | integer 1–6 | Servings per pot. Ingredient quantities stay fixed. |
| `foodPercent` | `100` | integer 50–200 | Percent of the listed food per portion. |
| `cookSeconds` | `35` | integer 5–180 | Base seconds per batch before modifiers. |
| `healing` | `true` | true / false | Enable food health recovery. |
| `stamina` | `true` | true / false | Enable the temporary food stamina bonus. |

## Testing and troubleshooting

The release was checked with isolated Windows install, reinstall, configuration change, removal and conflict tests. Applied both XPath patches to temporary in-memory copies of the installed configuration. Checked every ingredient and icon ID, cooking pot and six new item IDs. No recipe was cooked in a live world. No live session, native Unix, Proton or multiplayer verification. English content only.

If missing, verify the active game profile, loader version and activation, then restart. If setup refuses an existing folder, back it up separately and check for edits. The duplicate check cannot detect all workshop or gameplay conflicts. File a bug with the game build, tag, enabled mods, reproduction steps and redacted error. Keep saves and personal paths private.

**Next test** — Check tooltips, jar economics and host-to-guest item transfers.

## Development and credits

Run `python -B -m unittest discover -s tests` then `python scripts/pack.py v1.0.0-beta.1` in a checkout. The player installer generates game files from the tables or template under `src/` using `scripts/manage.py`. Future version tags trigger the release workflow. The initial beta is uploaded by the portfolio publisher.

An unofficial malibuworkcrew project developed with AI assistance. Thanks to the game developers and modding community for the game and its extension points. Original code is MIT licensed. Game assets and third-party code remain with their owners. See [community listing](https://github.com/malibuworkcrew/7-Days-to-Die-Last-Call-Canteen/blob/main/COMMUNITY.md).
