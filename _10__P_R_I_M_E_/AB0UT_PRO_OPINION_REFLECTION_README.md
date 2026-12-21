# AB0UT Pro opinion/reflection patch

## Files

- `AB0UT_PRO_OPINION_REFLECTION_PATCH.diff` — unified patch against the supplied `ab0ut_prod` directory.
- `AB0UT_PRO_OPINION_REFLECTION_PATCH.zip` — changed/new files only, with package-relative paths.
- `AB0UT_PRO_OPINION_REFLECTION_BUILD.tar.gz` — complete patched source tree, including unchanged files.
- `AB0UT_PRO_OPINION_REFLECTION_TEST_RESULTS.txt` — verified test results and limitations.
- `AB0UT_PRO_OPINION_REFLECTION_SHA256.txt` — SHA-256 manifest.

## Apply the patch

From the root of a fresh extracted `ab0ut_prod` directory:

```bash
patch -p1 < AB0UT_PRO_OPINION_REFLECTION_PATCH.diff
```

Alternatively, extract the complete build archive into a new directory. Do not apply it over an active production workspace or database. Keep the original archive as an untouched rollback copy.

## Important

The patch preserves the 40 engine implementations present in the supplied Pro tarball. It does not claim to complete the separate ten-PRIME/39-subengine target architecture. It creates no additional engine identity; opinion reflection is a service/workflow coordinated by ARC and reuses EVD, VRF, KNW, DDC, LDG, OBS, CAL and PRD.

The legacy `install_ab0ut_part*.py` scripts are preserved as historical source generators for the pre-patch build. Do not rerun them over the patched tree: they can overwrite patched files.

Review `ab0ut/OPINION_REFLECTION_IMPLEMENTATION.md` in the full build for evidence-method limits, source metadata trust assumptions, policy rules, calibration, the local critic adapter and usage.
