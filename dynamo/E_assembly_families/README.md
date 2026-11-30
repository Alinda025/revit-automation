# E. Apartment plumbing assemblies as Revit families

A prefab assembly (pipes, fittings and accessories built together in the workshop) is easier to place, copy and schedule as one loadable family. This tool turns the selected elements into a family with its own origin and pipe connectors at the open ends, checks that no connector is lost, and loads it into the project.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `E_assembly_families_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `E_assembly_families_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Elements of the assembly: use the current selection | Boolean | `true` |
| Apartment type (used in the family name) | String | `Type A` |
| Family name prefix | String | `PREFAB` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Family template (.rft, Generic Model) | File Path | `C:\ProgramData\Autodesk\RVT 2024\Family Templates\English\Metric Generic Model.rft` |
| Connector position rule (mm) | Code Block | `1` |

## Steps

1. **Collect the selected elements**
2. **Set the local origin of the assembly**
3. **Find the open-end connectors**
4. **Build and save the family**
5. **Check that no connector is lost**
6. **Load the family into the project**

## Output

A loadable .rfa family with pipe connectors at the open ends, loaded into the project.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `E_assembly_families_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.

## Note

Check the family template path for your Revit version and language. The family is saved in your Windows temp folder before it is loaded.
