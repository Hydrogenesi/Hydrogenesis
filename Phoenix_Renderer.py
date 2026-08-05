# Phoenix Hybrid Renderer
# Generates nucleus, torus, seal, glyph, and echo PNG plates
# Output: C:\Users\Infin\Phoenix_Quantumonix\exports

const fs = require("fs");
const { createCanvas } = require("canvas");

# Load Phoenix Engine JSON
const frame = JSON.parse(fs.readFileSync("./exports/PhoenixFrame.json"));
const motion = JSON.parse(fs.readFileSync("./exports/PhoenixMotion.json"));
const echo1 = JSON.parse(fs.readFileSync("./exports/Echo1.json"));
const echo2 = JSON.parse(fs.readFileSync("./exports/Echo2.json"));
const echo3 = JSON.parse(fs.readFileSync("./exports/Echo3.json"));

# Canvas setup
const W = 1920;
const H = 1080;

function savePNG(name, drawFn) {
    const canvas = createCanvas(W, H);
    const ctx = canvas.getContext("2d");
    drawFn(ctx);
    fs.writeFileSync(`./exports/${name}.png`, canvas.toBuffer("image/png"));
}

function clamp(value, min, max) {
    return Math.max(min, Math.min(max, value));
}

function safeNumber(value, fallback = 0, fieldName = null) {
    if (typeof value === 'number' && Number.isFinite(value)) {
        return value;
    }

    if (fieldName) {
        console.warn(`Fallback used for missing or invalid field: ${fieldName}. Using ${fallback}.`);
    }

    return fallback;
}

function scaledLogRadius(base, rawValue, factor) {
    const value = safeNumber(rawValue, 0);
    const radius = base + Math.log10(Math.max(Math.abs(value), 1)) * factor;
    return clamp(radius, 20, Math.min(W, H) / 2 - 20);
}

# Hybrid Phoenix nucleus
savePNG("nucleus", ctx => {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(255,120,0,0.9)";
    ctx.lineWidth = 8;

    const rotation = safeNumber(motion.rotation, 0);
    const r = scaledLogRadius(180, rotation, 10);

    ctx.beginPath();
    ctx.arc(W/2, H/2, r, 0, Math.PI * 2);
    ctx.stroke();
});

# Hybrid Phoenix torus
savePNG("torus", ctx => {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(255,200,80,0.7)";
    ctx.lineWidth = 12;

    const scaleValue = safeNumber(frame.scale, 1);
    const r = scaledLogRadius(350, scaleValue, 8);

    ctx.beginPath();
    ctx.arc(W/2, H/2, r, 0, Math.PI * 2);
    ctx.stroke();
});

# Hybrid Phoenix seal
savePNG("seal", ctx => {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(120,200,255,0.6)";
    ctx.lineWidth = 6;

    let sealValue = motion.curvature_mod;
    if (!Number.isFinite(sealValue)) {
        console.warn('motion.curvature_mod missing or invalid, falling back to motion.pulse');
        sealValue = motion.pulse;
    }
    if (!Number.isFinite(sealValue)) {
        console.warn('motion.pulse missing or invalid, falling back to motion.gradient');
        sealValue = motion.gradient;
    }
    const r = scaledLogRadius(500, safeNumber(sealValue, 1, 'sealValue'), 8);

    ctx.beginPath();
    ctx.arc(W/2, H/2, r, 0, Math.PI * 2);
    ctx.stroke();
});

# Glyph layer
savePNG("glyphs", ctx => {
    ctx.fillStyle = "black";
    ctx.fillRect(0, 0, W, H);

    ctx.fillStyle = "rgba(255,255,255,0.8)";
    ctx.font = "48px monospace";

    ctx.fillText("PHOENIX", W/2 - 120, H/2 - 300);
    ctx.fillText("QUANTUMONIX", W/2 - 200, H/2 + 300);
});

// Echo overlay
savePNG("echo_overlay", ctx => {
    ctx.fillStyle = "rgba(255,255,255,0.05)";
    ctx.fillRect(0, 0, W, H);

    ctx.strokeStyle = "rgba(255,0,0,0.3)";
    ctx.lineWidth = 3;

    let echoValue = echo1.Radius;
    if (!Number.isFinite(echoValue)) {
        console.warn('echo1.Radius missing or invalid, falling back to echo1.NucleusRadius');
        echoValue = echo1.NucleusRadius;
    }
    if (!Number.isFinite(echoValue)) {
        console.warn('echo1.NucleusRadius missing or invalid, falling back to echo1.ShellRadius');
        echoValue = echo1.ShellRadius;
    }
    if (!Number.isFinite(echoValue)) {
        console.warn('echo1.ShellRadius missing or invalid, falling back to echo1.Curvature');
        echoValue = echo1.Curvature;
    }
    const r = scaledLogRadius(250, safeNumber(echoValue, 1, 'echoValue'), 6);

    ctx.beginPath();
    ctx.arc(W/2, H/2, r, 0, Math.PI * 2);
    ctx.stroke();
});

console.log("Phoenix Engine hybrid plates generated.");
