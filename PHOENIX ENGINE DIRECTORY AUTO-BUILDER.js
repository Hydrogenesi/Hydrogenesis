// =====================================================
// PHOENIX ENGINE DIRECTORY AUTO-BUILDER
// =====================================================

var root = Folder("~/Phoenix_Engine");

var structure = [
    "jsx",
    "codex",
    "codex/Ceremonies",
    "codex/Entries",
    "assets",
    "assets/textures",
    "assets/audio",
    "assets/vo",
    "assets/color_scripts",
    "ae",
    "ae/comps",
    "ae/presets",
    "ae/renders"
];

for (var i = 0; i < structure.length; i++) {
    var f = Folder(root + "/" + structure[i]);
    if (!f.exists) f.create();
}

alert("Phoenix Engine directory structure created.");
