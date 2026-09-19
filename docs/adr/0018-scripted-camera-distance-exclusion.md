# Scripted camera distance exclusion

The committed-eye writer can run during character Skybound Arts. Main-view identity alone therefore cannot separate gameplay framing from scripted framing.

For PE timestamp 0x6A7DA26E, the main-view virtual update at RVA 0x941C00 reads DWORD +0xB8 at RVAs 0x941ED6 and 0x941F77, and clears it at RVA 0x941F84. The writer calls that update before committing eye/at at RVA 0x68CC67. The first of ten view arguments at RVA 0x22ADA9 resolves to the main view at RVA 0x7C23820.

When `ExcludeScriptedCameras` is enabled, a nonzero state skips the distance multiplier. Zero restores the configured multiplier. The state is read at the existing eye-store hook, without a separate transition hook or duration estimate. Legacy source-camera scaling hooks remain disabled.

The gate is enabled only for the verified executable build. On other builds, enabling exclusion disables the distance hook. The executable verification utility checks the camera call chain, virtual function, state instructions, and committed-eye store. Character Skybound Art playback and subsequent distance restoration have been verified at multiplier 1.8. Other characters, chained Skybound Arts, and boss camera sequences require separate coverage.

`ScriptedMinimumSeconds`, `ScriptedTailSeconds`, and `ScriptedMaximumSeconds` are obsolete and ignored. The default source configuration uses multiplier 1; deployment configuration may choose another value.
