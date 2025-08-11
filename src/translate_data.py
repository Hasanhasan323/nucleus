import os, gi, json
from gi.repository import Gio
def translate(data, language):
    try:
        data_file = Gio.resources_lookup_data(
            f"/page/codeberg/lo_vely/Nucleus/PeriodicTableJSON_{language}.json",
            Gio.ResourceLookupFlags.NONE,
        )
        decoded_text = data_file.unref_to_array().decode("utf-8")
        changes = json.loads(decoded_text)
    except Exception:
        return data # Return original, if no matching translation could be found
    for element in data["elements"]:
        if element["name"] in changes:
            properties = changes[element["name"]]
            keys = list(properties.keys())
            for key in keys:
                element[key] = properties[key]
    return data
