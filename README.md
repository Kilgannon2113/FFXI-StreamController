# FFXI StreamController

Control Final Fantasy XI through StreamController. Send commands directly to Windower with the press of a button.

## Features

* **Execute Command** - Send any Windower command with a single button press
* **Sequence Command** - Execute multiple commands in order with configurable delays
* **Per-command targeting** - Route commands to the focused window, a specific character, or all characters
* **Persistent configuration** - Commands and sequence settings are automatically saved
* **Stream Deck friendly workflows** - Built for fast multibox interaction

## Requirements

* StreamController 1.5.0-beta.13 or later
* [Windower 4](https://www.windower.net/) for FFXI
- Companion Windower addon/server component:
  - StreamDeckBridge
  - https://github.com/atperry7/StreamDeckBridge

### Companion Windower Addon

The plugin communicates with Windower through a companion addon/server component.

The addon handles:

* TCP communication
* Character routing
* Command forwarding

Without the addon running, commands cannot be delivered to FFXI clients.

## Installation

1. Install StreamController
2. Copy the plugin folder into your StreamController plugins directory.

Flatpak example:

```txt
~/.var/app/com.core447.StreamController/data/plugins/
```

3. Restart StreamController
4. Install and configure the companion Windower addon
5. Ensure the addon is loaded on all characters that should receive commands

## Command Targeting

Every action supports character targeting.

| Target     | Description                                               |
| ---------- | --------------------------------------------------------- |
| `@focus`   | Sends the command to the currently focused FFXI client    |
| `@main`    | Sends the command to the designated main/server character |
| `@all`     | Sends the command to all connected characters             |
| `Charname` | Sends the command to a specific character                 |

If the Character field is left blank, `@focus` is used automatically.

## Actions

### Execute Command

Sends a single command to Windower when pressed.

| Setting   | Description                                                    |
| --------- | -------------------------------------------------------------- |
| Character | (Optional) Target character name, `@focus`, `@main`, or `@all` |
| Command   | The Windower command to execute                                |

**Examples:**

* `input /ma "Cure IV" <t>`
* `input /ja "Hasso" <me>`
* `input /ws "Savage Blade" <t>`

