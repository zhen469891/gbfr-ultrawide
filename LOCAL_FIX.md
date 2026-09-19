# Camera distance update

The camera distance multiplier is suspended while a scripted camera is active and resumes when that state ends. The transition is driven by camera state rather than a duration estimate. Legacy upstream distance hooks remain disabled to avoid scaling the source camera or applying the multiplier twice.

The scripted-camera gate supports Steam Builds 24719688 (PE timestamp 0x6A7DA26E) and 24955526 (PE timestamp 0x6A8EC59E). Other builds skip the distance hook when exclusion is enabled. Existing timer settings are ignored; `ExcludeScriptedCameras` controls the state gate.

Build with `./build_zig.ps1 -Zig <zig.exe> -Version 0.3.7`. The default build version is 0.0.0-dev. Output: `dist/GBFRUltrawide.asi`.
