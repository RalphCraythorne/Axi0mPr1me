# Axi0mPr1me Tools

This is the repository-side root for managed local Windows PowerShell tools.

## Mirrored location

| Side | Root |
|---|---|
| Local Windows tools | `Z:\tools\` |
| Repository tools | `tools/\` |

Managed tool files preserve the same relative paths and identical bytes on both sides. Two-way reconciliation uses a last-common hash manifest. Divergent changes are preserved and reported as conflicts; they are never silently overwritten.

## Tool conventions

- Use atomic, unambiguous filenames, normally `VERB_OBJECT[_SCOPE].ps1`.
- Each tool has one coherent responsibility.
- Interactive numbered menus are the default.
- Windows PowerShell 5.1 is the default runtime.
- Tools intended for general reuse belong here and in the matching local `Z:\tools\` path.
- Commit and push authorised tool changes directly to `main`, using a normal non-force push.
- Never commit secrets or private keys.

See [Laptop PowerShell Creation Rules](../execution-procedures/LAPTOP_PS1_CREATION_RULES.md) for the complete creation, execution, mirroring and Git publication procedure.

This folder README makes the directory version-controllable; it is not an executable tool.
