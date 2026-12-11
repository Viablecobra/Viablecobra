ICON = {
    "code": '<path d="M8,7 L3,12 L8,17 M16,7 L21,12 L16,17 M14,5 L10,19"/>',
    "cube": '<path d="M12,3 L20,7.5 V16.5 L12,21 L4,16.5 V7.5Z M12,12 L20,7.5 M12,12 L4,7.5 M12,12 V21"/>',
    "search": '<circle cx="10" cy="10" r="6"/><path d="M15,15 L21,21"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11,18 H13"/>',
    "star": '<path d="M12,3 L14.6,9 L21,9.6 L16.2,13.9 L17.6,20.2 L12,17 L6.4,20.2 L7.8,13.9 L3,9.6 L9.4,9 Z"/>',
    "bolt": '<path d="M13,2 L5,13 H11 L10,22 L19,10 H13Z"/>',
    "wave": '<path d="M4,9 V15 M8,6 V18 M12,3 V21 M16,7 V17 M20,10 V14"/>',
    "hammer": '<path d="M4,20 L13,11"/><path d="M10,6 L15,3 L21,9 L18,14 Z"/>',
    "eye": '<path d="M2,12 C5,6 19,6 22,12 C19,18 5,18 2,12Z"/><circle cx="12" cy="12" r="3"/>',
    "fly": '<path d="M3,17 C8,17 8,7 14,7 H21 M17,3 L21,7 L17,11"/>',
    "pin": '<path d="M12,22 C12,22 5,14 5,9 A7,7 0 0 1 19,9 C19,14 12,22 12,22Z"/><circle cx="12" cy="9" r="2.5"/>',
    "chart": '<path d="M5,20 V12 M12,20 V5 M19,20 V9"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3,7 L12,13 L21,7"/>',
    "chat": '<path d="M4,5 H20 V16 H11 L7,20 V16 H4Z"/>',
    "plane": '<path d="M21,3 L3,11 L10,13 L12,20 Z M10,13 L21,3"/>',
    "layers": '<path d="M12,3 L21,8 L12,13 L3,8Z M3,13 L12,18 L21,13 M3,17.5 L12,22 L21,17.5"/>',
    "heart": '<path d="M12,20 C4,14 3,9 6,6.5 C8.5,4.5 11,6 12,8 C13,6 15.5,4.5 18,6.5 C21,9 20,14 12,20Z"/>',
    "sparkle": '<path d="M12,3 L13.8,10.2 L21,12 L13.8,13.8 L12,21 L10.2,13.8 L3,12 L10.2,10.2Z"/>',
    "term": '<rect x="2" y="3" width="20" height="18" rx="3"/><path d="M6,9 L10,12 L6,15 M12,16 H17"/>',
    "commit": '<circle cx="12" cy="12" r="4"/><path d="M3,12 H8 M16,12 H21"/>',
    "pr": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M6,8.5 V15.5 M18,15.5 V9 A3,3 0 0 0 15,6 H11 M13,3 L10,6 L13,9"/>',
    "issue": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="1.2"/>',
    "repo": '<path d="M5,4 H19 V20 H7 A2,2 0 0 1 5,18Z M5,18 A2,2 0 0 1 7,16 H19"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2,20 C2,15 16,15 16,20"/><circle cx="17" cy="9" r="2.5"/><path d="M17,14 C20,14 22,16 22,19"/>',
    "fork": '<circle cx="6" cy="5" r="2.5"/><circle cx="6" cy="19" r="2.5"/><circle cx="18" cy="8" r="2.5"/><path d="M6,7.5 V16.5 M18,10.5 C18,15 6,13 6,16.5"/>',
}

def icon(name, x, y, size, color):
    return (f'<g transform="translate({x},{y}) scale({size / 24:.3f})" fill="none" stroke="{color}" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g>')