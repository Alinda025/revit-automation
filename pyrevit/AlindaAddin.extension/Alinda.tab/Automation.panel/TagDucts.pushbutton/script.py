# -*- coding: utf-8 -*-
"""Tag Ducts: tags the ducts in the active view by system, with the right tag type.

Step 1  Ask for the minimum duct length, the tag type per system and whether to include linked models.
Step 2  Collect the ducts visible in the active view (and in loaded links, if chosen).
Step 3  Skip ducts shorter than the minimum length.
Step 4  Skip ducts that already have a tag in this view.
Step 5  Place each tag at the duct midpoint with a small offset, all in one transaction (one undo).
Step 6  Show a summary: tagged and skipped.

Works with pyRevit on Revit 2024 and 2025 (IronPython 2.7 or CPython 3).
"""
from pyrevit import revit, DB, forms, script

doc = revit.doc
view = doc.ActiveView
output = script.get_output()

TAG_OFFSET_MM = 150.0       # fixed rule: tag sits this far above the duct midpoint (in model mm)


def mm(value):
    return DB.UnitUtils.ConvertToInternalUnits(float(value), DB.UnitTypeId.Millimeters)


def id_int(element_id):
    return element_id.Value if hasattr(element_id, 'Value') else element_id.IntegerValue


def symbol_label(symbol):
    type_name = symbol.get_Parameter(DB.BuiltInParameter.SYMBOL_NAME_PARAM).AsString()
    return '%s : %s' % (symbol.Family.Name, type_name)


def system_name(duct):
    """Duct system type name, e.g. Supply Air / Exhaust Air / Outdoor Air (also for linked ducts)."""
    parameter = duct.get_Parameter(DB.BuiltInParameter.RBS_DUCT_SYSTEM_TYPE_PARAM)
    if parameter is not None and parameter.AsValueString():
        return parameter.AsValueString()
    return '(no system)'


# ---------- Step 1: options ----------
if not isinstance(view, (DB.ViewPlan, DB.ViewSection)):
    forms.alert('Open a floor plan or section view first.', exitscript=True)

min_length_text = forms.ask_for_string(default='500', prompt='Minimum duct length to tag (mm):', title='Tag Ducts')
if min_length_text is None:
    script.exit()
try:
    min_length = mm(float(min_length_text))
except ValueError:
    forms.alert('"%s" is not a number.' % min_length_text, exitscript=True)

include_links = forms.alert('Also tag ducts in linked models?', yes=True, no=True)

# ---------- Step 2: collect ducts ----------
ducts = []   # (duct, link_instance or None, transform or None)
for duct in DB.FilteredElementCollector(doc, view.Id).OfCategory(DB.BuiltInCategory.OST_DuctCurves) \
        .WhereElementIsNotElementType():
    ducts.append((duct, None, None))

if include_links:
    for link in DB.FilteredElementCollector(doc, view.Id).OfClass(DB.RevitLinkInstance):
        link_doc = link.GetLinkDocument()
        if link_doc is None:
            continue
        for duct in DB.FilteredElementCollector(link_doc).OfCategory(DB.BuiltInCategory.OST_DuctCurves) \
                .WhereElementIsNotElementType():
            ducts.append((duct, link, link.GetTotalTransform()))

if not ducts:
    forms.alert('No ducts found in the active view.', exitscript=True)

# tag type per system
tag_types = dict((symbol_label(s), s) for s in DB.FilteredElementCollector(doc)
                 .OfCategory(DB.BuiltInCategory.OST_DuctTags).OfClass(DB.FamilySymbol))
if not tag_types:
    forms.alert('No duct tag family is loaded in this project.', exitscript=True)

tag_for_system = {}
for name in sorted(set(system_name(d) for d, l, t in ducts)):
    choice = forms.SelectFromList.show(sorted(tag_types.keys()), title='Tag type for system: %s' % name,
                                       button_name='Use this tag', multiselect=False)
    if choice is None:
        script.exit()
    tag_for_system[name] = tag_types[choice]

# ---------- Step 4 (prepared): ducts that already have a tag in this view ----------
tagged = set()
for tag in DB.FilteredElementCollector(doc, view.Id).OfClass(DB.IndependentTag):
    for link_id in tag.GetTaggedElementIds():
        tagged.add((id_int(link_id.LinkInstanceId), id_int(link_id.LinkedElementId), id_int(link_id.HostElementId)))


def already_tagged(duct, link):
    if link is None:
        return any(key[2] == id_int(duct.Id) for key in tagged)
    return any(key[0] == id_int(link.Id) and key[1] == id_int(duct.Id) for key in tagged)


# ---------- Steps 3-5: filter and place tags in one transaction ----------
counts = {'tagged': 0, 'short': 0, 'already tagged': 0, 'no location': 0}
with revit.Transaction('Tag ducts'):
    for type_symbol in tag_for_system.values():
        if not type_symbol.IsActive:
            type_symbol.Activate()
    for duct, link, transform in ducts:
        curve = duct.Location.Curve if isinstance(duct.Location, DB.LocationCurve) else None
        if curve is None:
            counts['no location'] += 1
            continue
        if curve.Length < min_length:
            counts['short'] += 1
            continue
        if already_tagged(duct, link):
            counts['already tagged'] += 1
            continue
        midpoint = curve.Evaluate(0.5, True)
        reference = DB.Reference(duct)
        if link is not None:
            midpoint = transform.OfPoint(midpoint)
            reference = reference.CreateLinkReference(link)
        point = midpoint + view.UpDirection.Multiply(mm(TAG_OFFSET_MM))
        DB.IndependentTag.Create(doc, tag_for_system[system_name(duct)].Id, view.Id, reference, False,
                                 DB.TagOrientation.Horizontal, point)
        counts['tagged'] += 1

# ---------- Step 6: summary ----------
output.print_md('## Tag Ducts')
output.print_md('**Tagged:** %d' % counts['tagged'])
output.print_md('**Skipped (shorter than %s mm):** %d' % (min_length_text, counts['short']))
output.print_md('**Skipped (already tagged):** %d' % counts['already tagged'])
if counts['no location']:
    output.print_md('**Skipped (no duct centre line):** %d' % counts['no location'])
