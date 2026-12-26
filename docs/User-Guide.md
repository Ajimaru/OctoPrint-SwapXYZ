# User Guide

Swap-XYZ changes the jog moves OctoPrint sends to the printer, from the buttons on the
**Control** tab as well as from the API: it can swap the X and Y axes and reverse the
direction of X, Y or Z. Nothing else is touched; G-code from files, the terminal and other
plugins goes to the printer unchanged. Settings are described on the
[Configuration](Configuration.md) page.

The interface follows OctoPrint's language setting; English and German are included.

## How it works

```mermaid
flowchart LR
    jog["Jog<br/>Control tab, API, other plugins"] --> wrap["Swap-XYZ<br/>wraps OctoPrint's jog"]
    wrap --> swap{"Swap on?"}
    swap -- "yes" --> sw["y becomes x<br/>{x: 10}"]
    swap -- "no" --> rev
    sw --> rev{"Reverse that axis?<br/>(relative jogs)"}
    rev -- "yes" --> neg["Flip the sign<br/>{x: -10}"]
    rev -- "no" --> conn
    neg --> conn["Connection<br/>serial, Moonraker, Bambu, ..."]
    other["Print files, terminal,<br/>other G-code"] --> conn
```

1. Swap-XYZ wraps OctoPrint's jog command when OctoPrint starts, before any connection gets it.
2. If swapping is on, X becomes Y and Y becomes X.
3. If the resulting axis is set to be reversed, the sign of its distance is flipped. Absolute
   jogs (a target position, API only) are swapped but keep their sign.
4. Z is never swapped, only reversed when that is enabled.

The connection then turns the jog into G-code as usual, so the result is the same with every
connector.

## Typical setups

| Printer                                           | Settings                          |
| ------------------------------------------------- | --------------------------------- |
| X and Y motors wired the other way round          | Swap on                           |
| Bed moves on Z, Z buttons feel upside down        | Swap off, Reverse Z               |
| Camera mounted so that Y appears mirrored         | Swap off, Reverse Y               |

## Where it works

Swap and reverse act on the jog itself, before the connection builds its G-code, so they work
with every connection type:

| Connection | OctoPrint 1.11.8+ | OctoPrint 2.x |
| --- | :---: | :---: |
| Serial / USB: Marlin (Prusa included), RepRapFirmware, … | ✅ | ✅ |
| Klipper through its virtual serial port (`/tmp/printer`) | ✅ | ✅ |
| Klipper through the Moonraker Connector | – | ✅ |
| Bambu Lab through the Bambu Connector | – | ✅ |
| Any other OctoPrint 2.0 connector | – | ✅ |

Prusa printers connect over USB like any other Marlin printer; OctoPrint 2.0 has no PrusaLink
or Prusa Connect connector. Swap X/Y, Reverse X, Reverse Y and Reverse Z all use the same
path, so each row applies to all four.

## Requirements

OctoPrint 1.11.8 or newer on Python 3.9–3.15. On older OctoPrint versions the plugin logs an
error and does not load.
