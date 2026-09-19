# Camera layout for Build 24955526

PE timestamp `0x6A8EC59E` is supported alongside the previous executable builds. The ten view-update call sites beginning at RVA `0x22ADA9` remain intact. Their first argument now resolves to the main view at `0x7C24860`; the writer moved to `0x68CB00`, and the committed-eye store moved to `0x68D037`.

The main-view vtable is at `0x54BCB58`. Its update entry at slot `+0x20` points to `0x941FE0`, which tail-calls `0x942110`. The scripted-camera DWORD remains at context offset `+0xB8`: the implementation reads it at `0x9422B6` and `0x942357`, and clears it at `0x942364`. The distance gate therefore retains its existing behavior.

`tools/verify_camera_build.py` checks the executable profile, all ten camera call targets, the main context, update entry, tail call, state instructions, and final eye-store bytes. Existing feature signatures still match; hook instruction boundaries, resolution tables, and the frame-time table have been checked. In-game playback on this build requires separate verification.
