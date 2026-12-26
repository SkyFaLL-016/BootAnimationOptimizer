# Boot Animation Optimizer

Systemless Android boot animation optimization for the Samsung Galaxy F62 running Project Infinity-X 4.2 (23 November 2026 build).

A single-device test reduced Android boot completion from 45.696 s to 19.547 s (57.22%). This is not a universal performance guarantee. The builder changes three playback mode characters from `c` to `p`, allowing interruption when Android requests exit. The animation may end earlier visually.

## Build locally

Requires Python 3.9+ and ADB. Disable any existing animation override and reboot before pulling the original archive.

```powershell
adb pull /system/media/bootanimation.zip .
python tools/build_module.py bootanimation.zip
python -m unittest discover -s tests -v
```

The builder accepts only the exact tested source SHA-256. It refuses other archives and existing output files. Original graphics are not distributed here. The generated module is local-only unless redistribution permission is established.

## Install and restore

Install `dist/boot_animation_optimization_ksu.zip` in a compatible KernelSU manager with system mounting support, then reboot. Do not flash through Odin. Keep a recovery method available. Disable or uninstall the module and reboot to restore the original animation. No background scripts are included.

Check `adb shell bootstat -p` and `adb logcat -b all -d` for boot completion and timeout. The rebuilt package is not byte-identical to the previously tested module; device validation is required.

See [compatibility](docs/COMPATIBILITY.md) and [benchmarks](docs/BENCHMARKS.md).
