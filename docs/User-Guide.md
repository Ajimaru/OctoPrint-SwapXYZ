# User Guide

SwapXYZ changes what OctoPrint's jog buttons on the **Control** tab send to the printer: it
can swap the X and Y axes and reverse the direction of X, Y or Z. Nothing else is touched;
G-code from files, the terminal and other plugins goes to the printer unchanged. Settings are
described on the [Configuration](Configuration.md) page.

## How it works

```mermaid
flowchart LR
    jog["Jog button<br/>Y +10"] --> hook["G-code queuing hook<br/>(tag trigger:printer.jog)"]
    other["Print files, terminal,<br/>other plugins"] --> hook
    hook -- "not a jog command" --> printer["Printer"]
    hook -- "jog command" --> swap{"Swap on?"}
    swap -- "yes" --> sw["Y becomes X<br/>G91 G1 X10"]
    swap -- "no" --> rev
    sw --> rev{"Reverse that axis?"}
    rev -- "yes" --> neg["Flip the sign<br/>G91 G1 X-10"]
    rev -- "no" --> printer
    neg --> printer
```

1. OctoPrint tags every command created by a jog button with `trigger:printer.jog`.
2. SwapXYZ rewrites only those commands: if swapping is on, X becomes Y and Y becomes X.
3. If the resulting axis is set to be reversed, the sign of its distance is flipped.
4. Z is never swapped, only reversed when that is enabled.

## Typical setups

| Printer                                           | Settings                          |
| ------------------------------------------------- | --------------------------------- |
| X and Y motors wired the other way round          | Swap on                           |
| Bed moves on Z, Z buttons feel upside down        | Swap off, Reverse Z               |
| Camera mounted so that Y appears mirrored         | Swap off, Reverse Y               |

## Where it works

SwapXYZ uses OctoPrint's `octoprint.comm.protocol.gcode.queuing` hook, so it only affects
printers whose commands pass through that hook.

| Connection | OctoPrint 1.11.8+ | OctoPrint 2.x | Why |
| --- | :---: | :---: | --- |
| Serial / USB: Marlin (Prusa included), RepRapFirmware, … | ✅ | ✅ | Jog G-code goes through the serial path and the hook. |
| Klipper through its virtual serial port (`/tmp/printer`) | ✅ | ✅ | Same serial path. |
| Klipper through the Moonraker Connector | – | ❌ | Sends G-code straight to Moonraker, bypassing the hook. |
| Bambu Lab through the Bambu Connector | – | ❌ | Sends G-code straight to the printer's API, bypassing the hook. |

Prusa printers connect over USB like any other Marlin printer; OctoPrint 2.0 has no PrusaLink
or Prusa Connect connector. Swap X/Y, Reverse X, Reverse Y and Reverse Z all use the same
path, so each row applies to all four.

The connector plugins introduced in OctoPrint 2.0 build their own G-code and hand it to the
printer directly, without dispatching OctoPrint's G-code hooks. Swapping and reversing have
no effect there and the settings are simply ignored. This affects every plugin that rewrites
G-code through those hooks.

## Requirements

OctoPrint 1.11.8 or newer on Python 3.9–3.15. On older OctoPrint versions the plugin logs an
error and does not load.
