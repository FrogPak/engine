"""App categories: the freedesktop menu specification's main categories, under the names the landing page shows."""
import re

# Spec name -> label, in the order the landing page lists labels.
LABELS = {
    "AudioVideo": "Audio & Video",
    "Audio": "Audio & Video",
    "Video": "Audio & Video",
    "Development": "Development",
    "Education": "Education",
    "Game": "Games",
    "Graphics": "Graphics",
    "HealthFitness": "Health & Fitness",
    "Network": "Networking",
    "Office": "Office",
    "Science": "Science",
    "Settings": "Settings",
    "System": "System",
    "Utility": "Utilities",
}
OTHER = "Other"
ORDER = list(dict.fromkeys(LABELS.values())) + [OTHER]
DESKTOP_ID_RE = re.compile(r"^[A-Za-z0-9._-]+\.desktop$")


def from_desktop(text):
    """The Categories= of a desktop file's [Desktop Entry] group."""
    group = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("[") and line.endswith("]"):
            group = line[1:-1]
        elif group == "Desktop Entry" and line.startswith("Categories") and "=" in line:
            key, value = line.split("=", 1)
            if key.strip() == "Categories":
                return [name.strip() for name in value.split(";") if name.strip()]
    return []


def labels(names):
    """The labels for spec names, in ORDER; Other when none is a main category."""
    found = {LABELS[name] for name in names if name in LABELS}
    return [label for label in ORDER if label in found] or [OTHER]
