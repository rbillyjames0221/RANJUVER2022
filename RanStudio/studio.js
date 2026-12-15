"use strict";
const byId = id => document.getElementById(id);
const PAGE = 60;
let files = [], filtered = [], page = 0, current;
const saved = new Set();
function element(tag, text, cls) {
    const el = document.createElement(tag);
    el.textContent = text;
    if (cls) el.className = cls;
    return el;
}
function needsReview(row) {
    if (row.tail_bytes || row.partial?.length) return true;
    if (["EXCLUDED", "DIRECT_PATHS_FOUND", "ATTACHMENT_PATHS_FOUND"].includes(row.state)) return false;
    return !row.outputs || /BLOCKED|MISSING|PARTIAL|PENDING|FAILED|RECOVERED|OPAQUE|PREFIX_ONLY|UNVERIFIED/.test(row.state);
}
function label(value) {
    return String(value).toLowerCase().replaceAll("_", " ");
}
function show(row) {
    current = row;
    const box = byId("details");
    box.scrollTop = 0;
    box.replaceChildren();
    if (!row) {
        box.append(element("p", "No matching files. Adjust the search or filters."));
        return;
    }
    const button = element("button", saved.has(row) ? "Remove from review" : "Add to review");
    button.onclick = () => {
        if (saved.has(row)) saved.delete(row);
        else saved.add(row);
        refresh(false);
    };
    box.append(element("h2", row.source.split("/").pop()), element("code", row.source),
        element("p", label(row.state), needsReview(row) ? "flag" : "ok"), button);
    if (row.reason) box.append(element("p", row.reason, "flag"));
    if (row.sha256) box.append(element("p", "SHA-256 " + row.sha256, "path"));
    if (row.decoder_state) box.append(element("p", label(row.decoder_state) + " · " + row.clips +
        " clips · " + row.tail_bytes + " unread bytes"));
    if (row.bone) box.append(element("p", "Mount bone · " + row.bone));
    for (const part of row.pieces || []) {
        box.append(element("p", "Slot " + part.slot + " · " + part.container));
    }
    for (const p of row.partial || []) {
        box.append(element("div", p.source.split("/").pop() + " · " + label(p.state), "entry flag"));
    }
    const deps = [...(row.dependencies || [])].sort((a,b) => Number(a.state === "FOUND") - Number(b.state === "FOUND"));
    for (const d of deps) {
        const item = element("div", d.role + " · " + d.reference, "entry");
        item.append(element("span", d.state === "FOUND" ? (d.path || "found") : label(d.state) + (d.path ? " · " + d.path : ""), d.state === "FOUND" ? "path" : "flag"));
        box.append(item);
    }
    for (const [name, hash] of Object.entries(row.outputs || {})) {
        const item = element("div", row.folder + "/" + name, "entry");
        item.append(element("code", hash));
        box.append(item);
    }
}
function draw() {
    const rows = byId("rows");
    rows.replaceChildren();
    const start = page * PAGE;
    const slice = filtered.slice(start, start + PAGE);
    byId("count").textContent = filtered.length ? (start+1) + "–" + (start+slice.length) + " of " + filtered.length : "0 matching";
    byId("prev").disabled = !page;
    byId("next").disabled = start + PAGE >= filtered.length;
    if (!slice.includes(current)) current = slice[0];
    for (const f of slice) {
        const item = element("button", (saved.has(f) ? "★ " : "") + f.source.split("/").pop());
        item.setAttribute("aria-current", String(current === f));
        item.append(element("span", label(f.state), needsReview(f) ? "flag" : "path"));
        item.onclick = () => {
            rows.querySelector('[aria-current=true]')?.setAttribute("aria-current","false");
            item.setAttribute("aria-current","true");
            show(f);
        };
        rows.append(item);
    }
    show(current);
}
function refresh(reset = true) {
    const term = byId("search").value.trim().toLowerCase();
    const state = byId("state").value;
    filtered = files.filter(f => (!state || f.state === state) &&
        (!byId("selected").checked || saved.has(f)) && (!byId("issues").checked || needsReview(f)) &&
        (!term || f.source.toLowerCase().includes(term) || f.dependencies?.some(d =>
            d.reference.toLowerCase().includes(term))));
    page = reset ? 0 : Math.min(page, Math.max(0, Math.ceil(filtered.length/PAGE)-1));
    if (reset) document.querySelector(".list").scrollTop = 0;
    byId("download").disabled = !saved.size;
    byId("download").textContent = "Save review list (" + saved.size + ")";
    draw();
}
byId("file").onchange = async event => {
    const file = event.target.files[0];
    if (!file) return;
    try {
        if (file.size > 128 * 1024 * 1024) throw Error();
        const report = JSON.parse(await file.text());
        const roster = report.schema === "ran-roster-v1";
        const accessories = report.schema === "ran-accessories-v1";
        if (!Array.isArray(report.files) || report.files.length !== report.total || !report.total ||
            (!roster && !accessories && !report.converter_id) ||
            report.files.some(f => typeof f.source !== "string" || typeof f.state !== "string" ||
                (f.partial && (!Array.isArray(f.partial) || f.partial.some(p => typeof p.source !== "string" || typeof p.state !== "string"))) ||
                (f.pieces && (!Array.isArray(f.pieces) || f.pieces.some(p => typeof p.container !== "string"))) ||
                (f.dependencies && (!Array.isArray(f.dependencies) || f.dependencies.some(d =>
                    typeof d.reference !== "string" || typeof d.state !== "string"))))) throw Error();
        files = report.files;
        saved.clear();
        byId("heading").textContent = accessories ? "Accessory dependencies" : roster ? "Character dependencies" : "Asset conversion";
        byId("caption").textContent = files.length + " files · " + files.filter(needsReview).length +
            " need review · " + (accessories ? "Bone and path checks only. Rendering is unverified." : roster ? "Direct paths only. Assembly is unverified." : "Outputs include intermediate data. Visual parity is unverified.");
        const counts = new Map();
        for (const f of files) counts.set(f.state, (counts.get(f.state) || 0) + 1);
        byId("state").replaceChildren(new Option("All states", ""));
        for (const [state,count] of [...counts].sort()) byId("state").add(new Option(label(state) + " (" + count + ")", state));
        byId("search").value = "";
        byId("issues").checked = byId("selected").checked = false;
        refresh();
    } catch {
        byId("caption").textContent = "Report rejected. Choose a valid roster, accessories or corpus JSON report under 128 MB.";
    } finally {
        event.target.value = "";
    }
};
for (const id of ["state","issues","selected","search"]) byId(id).oninput = () => refresh();
for (const id of ["prev","next"]) byId(id).onclick = () => {
    page += id === "prev" ? -1 : 1;
    document.querySelector(".list").scrollTop = 0;
    draw();
};
byId("download").onclick = () => {
    const entries = Array.from(saved, f => ({source:f.source, sha256:f.sha256, state:f.state,
        reason:f.reason, bone:f.bone, partial:f.partial, unresolved:f.dependencies?.filter(d => d.state !== "FOUND")}));
    const url = URL.createObjectURL(new Blob([JSON.stringify({schema:"ran-review-v1",entries}, null, 2)], {type:"application/json"}));
    const link = element("a", "Review");
    link.href = url;
    link.download = "ran-review.json";
    link.click();
    setTimeout(() => URL.revokeObjectURL(url),1000);
};
