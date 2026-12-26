<!-- markdownlint-disable MD033 -->

# Configuration

The settings are under **OctoPrint Settings → Swap-XYZ** and apply to the next jog command
after you save.

The options are on the **Settings** tab. The **Info** tab links to this wiki and names the
original maintainers.

<img src="../assets/img/settings.png" width="640" alt="Swap-XYZ settings">

## Settings

| Setting                   | Key         | Default | Description                                                                 |
| ------------------------- | ----------- | ------- | --------------------------------------------------------------------------- |
| Swap X and Y movements    | `swap`      | on      | The X jog buttons drive Y and the Y buttons drive X. Uncheck to only reverse. |
| Reverse X jog movements   | `reverse.X` | off     | Flip the direction of moves sent to the printer's X axis.                   |
| Reverse Y jog movements   | `reverse.Y` | off     | Flip the direction of moves sent to the printer's Y axis.                   |
| Reverse Z jog movements   | `reverse.Z` | off     | Flip the direction of Z moves, e.g. for printers whose bed moves on Z.      |

Reversing applies to the axis that is **sent to the printer**, which changes when swapping is
on. Example: with swapping on and **Reverse X** ticked, clicking OctoPrint's Y button moves
the printer's X axis in the opposite direction.

The Z axis is never swapped, so reversing Z always affects the Z button you click.

## config.yaml

The same options in `config.yaml`:

```yaml
plugins:
  swapxyz:
    swap: true
    reverse:
      X: false
      Y: false
      Z: false
```

Next: the [User Guide](User-Guide.md) shows what happens to a jog command and where the plugin
works.
