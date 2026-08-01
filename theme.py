# ---------------- COLOR THEMES ----------------

DARK = {
    "window_bg": "#1E1E2E",
    "panel_bg": "#2A2A3C",
    "text": "#FFFFFF",
    "subtext": "#B8B8CC",
    "empty": "#3A3A4E",
    "wall": "#0D0D14",
    "start": "#2ECC71",
    "goal": "#E74C3C",
    "visited": "#5DADE2",
    "path": "#F1C40F",
    "accent": "#9B59B6",
}

LIGHT = {
    "window_bg": "#F2F2F5",
    "panel_bg": "#FFFFFF",
    "text": "#1E1E2E",
    "subtext": "#5A5A6E",
    "empty": "#FFFFFF",
    "wall": "#2B2B2B",
    "start": "#27AE60",
    "goal": "#C0392B",
    "visited": "#AED6F1",
    "path": "#F4D03F",
    "accent": "#2980B9",
}


def get_theme(name="dark"):
    return DARK if name == "dark" else LIGHT
