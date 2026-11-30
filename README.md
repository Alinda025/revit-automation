# Revit automation: Dynamo scripts and a pyRevit add-in

Dynamo scripts and one pyRevit add-in for MEP modelling and prefabrication in Revit: placing elements in shafts,
routing sewage pipes clear of the structure, swapping products, checking prefab connections, building assembly
families, renumbering sheets and exporting a bill of materials.

These are clean, documented versions of the workflows I use in practice. Project data, client names and company
files are removed. More about the projects behind them: [my portfolio](https://alinda025.github.io/alinda.b/).

## Tools

| | Tool | Folder |
|---|---|---|
| A | Shaft-based element placement | [`dynamo/A_shaft_placement`](dynamo/A_shaft_placement) |
| B | Clash-free sewage routing | [`dynamo/B_clash_free_routing`](dynamo/B_clash_free_routing) |
| C | Product swap: Wavin ↔ Geberit | [`dynamo/C_product_swap`](dynamo/C_product_swap) |
| D | Connection checker for prefab assemblies | [`dynamo/D_connection_checker`](dynamo/D_connection_checker) |
| E | Apartment plumbing assemblies as Revit families | [`dynamo/E_assembly_families`](dynamo/E_assembly_families) |
| F | Duct tagging tool (pyRevit) | [`pyrevit`](pyrevit) |
| G | Sheet renumbering | [`dynamo/G_sheet_renumbering`](dynamo/G_sheet_renumbering) |
| H | Bill of materials export | [`dynamo/H_bom_export`](dynamo/H_bom_export) |

## Two versions of every Dynamo script

| File | Use it to |
|---|---|
| `*_steps.dyn` | Read and check the logic. One Python node per step (**Step 1 – …**, **Step 2 – …**), run left to right. |
| `*_single.dyn` | Run it quickly. The same code in one Python node, split into `# Step N` sections. |

Every graph is laid out the same way:

- **Green group:** controllable inputs. Change these per project. They also show in Dynamo Player.
- **Grey group:** fixed rules (company standards such as clearances, rounding or mapping tables).
- **Blue group:** the algorithm.
- **Orange group:** the result, in a Watch node.

## Requirements

- Revit 2024 with Dynamo 2.17 (built in). Revit 2025 with Dynamo 3.x also works; see the notes below.
- Python nodes use the **CPython3** engine.
- The pyRevit add-in needs [pyRevit](https://github.com/pyrevitlabs/pyRevit) 4.8 or newer.

## Revit 2025 notes

- Dynamo 3.x asks to save the graph in the new format the first time you open it. That is expected.
- In Revit 2025 the Python engine is called **PythonNet3** (or CPython3 with the DynamoPythonNet package).
  If a node shows a warning about the engine, open it and pick the available Python 3 engine.
- Element ids are 64-bit in Revit 2024 and 2025. The scripts read them with `ElementId.Value` and only fall
  back to `IntegerValue` in older versions, so ids work in both.

## Safety

- Every graph is set to **Manual** run mode, so nothing runs until you press Run.
- Tools that change the model (A, B, C, E, G) have a preview input or change only what you selected.
- Test on a copy of the model first.

## Licence

MIT. See [LICENSE](LICENSE).
