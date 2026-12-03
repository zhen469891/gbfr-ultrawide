# Camera distance update

The camera distance multiplier is suspended while a scripted camera is active and resumes when that state ends. The transition is driven by camera state rather than a duration estimate. Legacy upstream distance hooks remain disabled to avoid scaling the source camera or applying the multiplier twice.

The scripted-camera gate supports Steam Builds 24719688, 24955526, and 26700131 (game 2.1.1). Existing timer settings are ignored. `ExcludeScriptedCameras` controls the state gate.

Build with `./build_zig.ps1 -Zig <zig.exe> -Version 0.3.8`. The default build version is 0.0.0-dev. Output: `dist/GBFRUltrawide.asi`.
