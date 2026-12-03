# Camera layout for Build 24955526

PE timestamp `0x6A8EC59E` is supported alongside the previous executable builds. The ten view-update call sites beginning at RVA `0x22ADA9` remain intact. Their first argument now resolves to the main view at `0x7C24860`; the writer moved to `0x68CB00`, and the committed-eye store moved to `0x68D037`.

The main-view vtable is at `0x54BCB58`. Its update entry at slot `+0x20` points to `0x941FE0`, which tail-calls `0x942110`. The scripted-camera DWORD remains at context offset `+0xB8`: the implementation reads it at `0x9422B6` and `0x942357`, and clears it at `0x942364`. The distance gate therefore retains its existing behavior.

`tools/verify_camera_build.py` checks the executable profile, all ten camera call targets, the main context, update entry, tail call, state instructions, and final eye-store bytes. Existing feature signatures still match; hook instruction boundaries, resolution tables, and the frame-time table have been checked. In-game playback on this build requires separate verification.

## Addendum: game v2.1.1 (PE timestamp `0x6AF45430`)

The view-update call chain moved to RVA `0x2254A3`; its first argument resolves to the main view at `0x7D29500`. Writer `0x69F710`, committed-eye store `0x69FC47`, main-view vtable `0x5574C18`, update entry `0x95F370`; the `+0xB8` state is read at `0x95F646` / `0x95F6E7` and cleared at `0x95F6F4`. `CamDistCommit()` re-checks the call bytes, eye-store bytes and state-clear bytes at runtime and disables only the distance multiplier on mismatch. On 2.1.1 the generic CutsceneFOV signature matches functions with a different stack layout, so that build pins the original cutscene site (`0x317B1C9`) and requires the exact 4-hit signature. Offline-verified only; in-game verification pending.
