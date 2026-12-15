/* RAN Studio mobile-first *draft-only* editor.
 * No game server, binary serializer, effect renderer or R2 integration.
 * This file MUST NOT be mistaken for a production content/GM editing API.
 */
"use strict";

const STORAGE_KEY = "ran-studio-mobile-draft-v1";
const EXPORT_FORMAT = "ran-studio-mobile-draft-v1";
const MAX_IMPORT_BYTES = 1024 * 1024;
const field = (key, label, type = "text", hint = "") =>
  ({ key, label, type, hint });
const defs = (id, name, source, description, fields, group = "legacy") =>
  ({ id, name, source, description, fields, group, readOnly: false });

const CATALOG = [
  defs("items", "ItemEdit", "RanSource/EditorItem",
    "Original item and equipment attributes, requirements, values and links.",
    [field("itemType", "Item type"), field("classRestriction", "Class restrictions"),
     field("modelRef", "Equipment / model ref"), field("skillRef", "Skill ref"),
     field("price", "Price", "number"), field("properties", "Item properties (JSON)", "json")]),
  defs("generation", "GenItem / Drops", "RanSource/EditGenItem",
    "Drop tables, generated item outcomes and conditions; probabilities require original server-rule fixtures.",
    [field("dropGroup", "Drop group"), field("monsterRef", "Monster ID"),
     field("itemRef", "Item ID"), field("probability", "Probability expression"),
     field("conditions", "Conditions (JSON)", "json")]),
  defs("mix", "ItemMix", "RanSource/EditorItemMix",
    "Crafting and upgrade recipes with exact server validation pending.",
    [field("inputs", "Required item IDs (JSON)", "json"),
     field("result", "Output item ID"), field("cost", "Currency cost", "number"),
     field("successRule", "Result/rate rule")]),
  defs("skills", "SkillEdit", "RanSource/EditorSkill",
    "Skill records and references to animations, effects and authoritative calculations.",
    [field("class", "Class"), field("level", "Skill level", "number"),
     field("animationRef", "Animation ID"), field("effectRef", "Effect ID"),
     field("cooldown", "Cooldown (source units)"), field("cost", "SP/MP cost (source units)"),
     field("targets", "Targeting properties (JSON)", "json")]),
  defs("mobnpc", "MobNpc", "RanSource/EditorMobNpc",
    "Crow/monster/NPC model, AI pattern, shop, skills, spawn/drop references.",
    [field("kind", "Type (monster/NPC)"), field("modelRef", "Model / skin ref"),
     field("aiPattern", "AI pattern"), field("skillRefs", "Skill IDs (JSON)", "json"),
     field("npcShopRef", "Shop ID"), field("dropRef", "Generation ref")]),
  defs("npcaction", "NPC Actions", "RanSource/EditorNpcAction",
    "NPC talk trees, actions, quest conditions and translation IDs.",
    [field("npcRef", "NPC ID"), field("dialogRef", "Dialogue / NTK ref"),
     field("conditions", "Conditions (JSON)", "json"),
     field("responses", "Choices and action IDs (JSON)", "json")]),
  defs("quests", "QuestEdit", "RanSource/EditorQuest",
    "Steps, goals, NPC links and server-awarded rewards.",
    [field("questGroup", "Quest group"), field("prerequisites", "Prerequisites (JSON)", "json"),
     field("steps", "Steps (JSON)", "json"), field("rewards", "Rewards (JSON)", "json")]),
  defs("activities", "Activity", "RanSource/EditorActivity",
    "Activity schedules, gates, milestones and server-owned reward conditions.",
    [field("start", "Start condition"), field("end", "End condition"),
     field("schedule", "Schedule (JSON)", "json"), field("rewards", "Rewards (JSON)", "json")]),
  defs("level", "World / Level", "RanSource/EditorLevel",
    "WLD/LEV/MMP terrain, object placement, weather, lighting and collision metadata.",
    [field("mapId", "Legacy map ID"), field("worldFile", "WLD reference"),
     field("levelFile", "LEV reference"), field("minimap", "MMP reference"),
     field("placements", "Placed objects (JSON)", "json"),
     field("weather", "Weather metadata (JSON)", "json")]),
  defs("maplist", "MapsList", "RanSource/EditorMapsList",
    "Map registry, connectivity, level requirements and transitions.",
    [field("mapId", "Legacy map ID"), field("gates", "Gates (JSON)", "json"),
     field("transitions", "Connected maps (JSON)", "json")]),
  defs("skinchar", "SkinChar / Character", "RanSource/EditorSkinChar",
    "Rigs, skin materials, animation links and attachment profiles.",
    [field("skeleton", "Skeleton ID"), field("skin", "Skin reference"),
     field("animationRefs", "Animations (JSON)", "json"),
     field("attachments", "Bones and sockets (JSON)", "json")]),
  defs("skinpiece", "SkinPiece", "RanSource/EditorSkinPiece",
    "Equipment and piece model composition, sockets, materials and variants.",
    [field("pieceRef", "Piece / model ID"), field("socket", "Socket / bone"),
     field("material", "Material reference"), field("variants", "Variants (JSON)", "json")]),
  defs("taxi", "Taxi / Travel", "RanSource/EditorTaxi",
    "Travel stations, routes and server-owned costs.",
    [field("mapId", "Map ID"), field("stations", "Stations (JSON)", "json"),
     field("price", "Cost expression"), field("destination", "Destination ID")]),
  defs("text", "TextEdit", "RanSource/EditorText",
    "Localization and original string/table IDs, language fallback and placeholders.",
    [field("textId", "Original text ID"), field("locale", "Locale"),
     field("value", "Localized string", "textarea"),
     field("placeholders", "Placeholders (JSON)", "json")]),
  defs("vfx", "Effect Tool", "RanSource/Lib_Engine/DxEffect",
    "EGP effect graph and material/timeline draft. Real EGP read/write and GPU preview NOT connected.",
    [field("effectId", "Original effect ID"), field("effectClass", "Effect subclass"),
     field("materialRef", "Material / texture ref"), field("blend", "Blend/depth state"),
     field("lifetime", "Lifetime in original units"), field("emitters", "Emitters and timelines (JSON)", "json")],
    "effects"),
  defs("charfx", "CharEffect Tool", "RanSource/Lib_Engine/DxEffect/Char",
    "EFFSKIN attachments and character effects; actual bone animation preview needs legacy decoder.",
    [field("effectId", "Effect ID"), field("skeleton", "Skeleton ID"),
     field("bone", "Socket/bone name"), field("transform", "Local transform (JSON)", "json"),
     field("events", "Character animation events (JSON)", "json")], "effects"),
  defs("materials", "Material / Shader", "RanSource/Lib_Engine/Meshs/DxMaterial*",
    "D3D9 material and texture sampling adapters to Vulkan/GLES/Metal.",
    [field("textureRef", "Texture ref"), field("alphaMode", "Alpha mode"),
     field("culling", "Cull/depth mode"), field("shaderProfile", "Shader variant"),
     field("uv", "UV transforms (JSON)", "json")], "effects"),
  defs("weather", "Sky / Water / Weather", "RanSource/Lib_Engine/DxEffect",
    "Render-state and timeline metadata for sky, fog, rain, water, river and weather.",
    [field("zone", "World / region ID"), field("sky", "Sky preset"),
     field("fog", "Fog properties (JSON)", "json"), field("water", "Water properties (JSON)", "json"),
     field("weather", "Weather transitions (JSON)", "json")], "effects"),
  defs("uistudio", "UI / Controls", "RanSource/Lib_Engine/GUInterface",
    "Original XML control IDs, atlases, touch locations and responsive hierarchy.",
    [field("controlId", "Original XML control ID"), field("screen", "Screen"),
     field("parent", "Parent/control"), field("atlas", "Atlas reference"),
     field("touch", "Mobile interaction"), field("bounds", "Layout bounds (JSON)", "json")],
    "effects"),
  defs("audio", "Audio / Cues", "RanSource/Lib_Engine/DxSound",
    "Sound events, positioning, loops and portable audio asset metadata.",
    [field("sourceFile", "Sound file"), field("event", "Gameplay event"),
     field("loop", "Loop configuration"), field("attenuation", "3D attenuation")], "effects"),
  defs("shop", "NPC / Item Shop", "RanSource/GMTool/Logic/GMToolOdbcShop.cpp",
    "Staged shop catalog draft only; live purchases remain server-authoritative.",
    [field("shopId", "Shop ID"), field("entries", "Item offers (JSON)", "json"),
     field("currency", "Currency"), field("constraints", "Restrictions (JSON)", "json")],
    "operations"),
  defs("viewer", "GameViewer / Preview", "RanSource/GameViewer",
    "Asset list and preview request metadata (no native D3D or 3D output in this prototype).",
    [field("assetRef", "Asset native ID"), field("view", "Camera preset"),
     field("lighting", "Lighting preset")], "operations"),
  defs("emulator", "GameEmulator / Tests", "RanSource/GameEmulator",
    "Deterministic test scenario draft; no original gameplay simulator connected.",
    [field("fixture", "Fixture ID"), field("mapId", "Map ID"),
     field("actors", "Actors (JSON)", "json"), field("actions", "Actions (JSON)", "json")],
    "operations"),
  defs("archives", "RCC / FileCrypt", "RanSource/CryptionRCC + FileCrypt",
    "Conversion-job metadata. Original encryption/packed format readers are unavailable here.",
    [field("sourcePath", "Original relative path"), field("format", "Format variant"),
     field("exportTarget", "Target typed IR family")], "operations"),
  defs("patch", "R2 Release / Patching", "MobilePort + Cloudflare R2",
    "Release bundle metadata drafts. This cannot sign or upload a real R2 manifest.",
    [field("channel", "Release channel"), field("platform", "Platform/backend"),
     field("contentRevision", "Source content revision"), field("packRefs", "Packs (JSON)", "json")],
    "operations"),
  defs("admin", "GMTool / Admin", "RanSource/GMTool",
    "SECURE ADMIN API REQUIRED. Read-only description; no user, currency, item or DB modifications in browser.",
    [field("operation", "Proposed operation"), field("policy", "Server policy"),
     field("audit", "Audit requirement")], "operations"),
];
const ADM = CATALOG.find(x => x.id === "admin");
ADM.readOnly = true;
const COMMON_FIELDS = [
  field("nativeId", "Original RAN native ID", "text", "Required for future source mapping"),
  field("name", "Draft display name", "text", "Prototype-only display value"),
  field("notes", "Draft notes", "textarea", "Do not store secrets or player information"),
];

const $ = id => document.getElementById(id);
const refs = {
  modules: $("module-list"), search: $("module-search"), moduleCount: $("module-total"),
  title: $("current-title"), description: $("current-description"),
  source: $("current-source"), records: $("record-list"), empty: $("empty-records"),
  recordCount: $("record-count"), form: $("editor-form"), hint: $("editor-hint"),
  validation: $("validation-msg"), preview: $("preview-content"),
  add: $("add-btn"), duplicate: $("duplicate-btn"), del: $("delete-btn"),
  undo: $("undo-btn"), reset: $("reset-btn"), importer: $("import-file"),
  importButton: $("import-btn"), exportButton: $("export-btn"), toast: $("toast"),
};

function emptyState() { return { modules: {} }; }
function clone(x) { return JSON.parse(JSON.stringify(x)); }
function cleanState(value) {
  const result = emptyState();
  if (!value || typeof value !== "object" || !value.modules ||
      typeof value.modules !== "object") return result;
  for (const mod of CATALOG) {
    const records = value.modules[mod.id];
    if (!Array.isArray(records)) continue;
    result.modules[mod.id] = records.slice(0, 500).filter(record =>
      record && typeof record === "object" && typeof record._key === "string" &&
      record.data && typeof record.data === "object" && !Array.isArray(record.data)
    ).map(record => ({ _key: record._key, data: clone(record.data) }));
  }
  return result;
}
function loadSaved() {
  try { return cleanState(JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}")); }
  catch { return emptyState(); }
}
let state = loadSaved();
let moduleId = CATALOG[0].id;
let selectedKey = null;
let history = [];
let toastTimer = null;

function currentModule() { return CATALOG.find(x => x.id === moduleId); }
function currentRecords() {
  if (!state.modules[moduleId]) state.modules[moduleId] = [];
  return state.modules[moduleId];
}
function selectedRecord() {
  return currentRecords().find(record => record._key === selectedKey) || null;
}
function save() {
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }
  catch { toast("Browser storage full or unavailable; export your drafts."); }
}
function checkpoint() {
  history.push(JSON.stringify(state));
  if (history.length > 20) history.shift();
  refs.undo.disabled = !history.length;
}
function createNode(tag, text, className) {
  const el = document.createElement(tag);
  if (text !== undefined) el.textContent = String(text);
  if (className) el.className = className;
  return el;
}
function toast(message) {
  refs.toast.textContent = message;
  refs.toast.hidden = false;
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => { refs.toast.hidden = true; }, 3200);
}
function renderModules() {
  const q = refs.search.value.trim().toLowerCase();
  refs.modules.replaceChildren();
  let visible = 0;
  for (const mod of CATALOG) {
    if (q && !(mod.name + " " + mod.source + " " + mod.description).toLowerCase().includes(q))
      continue;
    visible++;
    const button = createNode("button", undefined, "module-item" + (mod.id === moduleId ? " active" : ""));
    button.type = "button";
    button.setAttribute("aria-current", mod.id === moduleId ? "page" : "false");
    const icon = createNode("span", mod.group === "effects" ? "FX" :
                                    mod.group === "operations" ? "OP" : "ED", "module-icon");
    const name = createNode("span", mod.name, "module-name");
    const count = createNode("span", String((state.modules[mod.id] || []).length), "module-count");
    button.append(icon, name, count);
    button.addEventListener("click", () => {
      moduleId = mod.id;
      selectedKey = null;
      render();
    });
    refs.modules.append(button);
  }
  refs.moduleCount.textContent = String(visible) + " / " + CATALOG.length;
}
function renderRecords() {
  const records = currentRecords();
  refs.records.replaceChildren();
  refs.recordCount.textContent = String(records.length);
  refs.empty.hidden = records.length > 0;
  for (const record of records) {
    const button = createNode("button", undefined,
      "record-btn" + (selectedKey === record._key ? " active" : ""));
    button.type = "button";
    button.setAttribute("role", "option");
    button.setAttribute("aria-selected", String(selectedKey === record._key));
    button.append(
      createNode("strong", record.data.name || "(untitled draft)"),
      createNode("small", record.data.nativeId || "Unassigned original ID")
    );
    button.addEventListener("click", () => {
      selectedKey = record._key;
      render();
    });
    refs.records.append(button);
  }
}
function getTextValue(value, kind) {
  if (value == null) return "";
  if (kind === "json") {
    if (typeof value === "string") return value;
    return JSON.stringify(value, null, 2);
  }
  return String(value);
}
function newInput(fieldDef, data, readOnly, parent) {
  const container = createNode("div", undefined,
    "field" + (fieldDef.type === "textarea" || fieldDef.type === "json" ? " wide" : ""));
  const id = "field-" + fieldDef.key;
  const label = createNode("label", fieldDef.label);
  label.htmlFor = id;
  const multiline = fieldDef.type === "textarea" || fieldDef.type === "json";
  const input = document.createElement(multiline ? "textarea" : "input");
  input.id = id;
  if (!multiline) input.type = fieldDef.type === "number" ? "number" : "text";
  input.value = getTextValue(data[fieldDef.key], fieldDef.type);
  input.disabled = readOnly;
  input.autocomplete = "off";
  let changedInThisFocus = false;
  input.addEventListener("focus", () => { changedInThisFocus = false; });
  input.addEventListener("input", () => {
    if (readOnly) return;
    let updated;
    if (fieldDef.type === "json") {
      try { updated = input.value.trim() ? JSON.parse(input.value) : null; }
      catch {
        refs.validation.textContent = "JSON invalid in " + fieldDef.label + " — edits not saved.";
        refs.validation.className = "validation warn";
        return;
      }
    } else if (fieldDef.type === "number") {
      updated = input.value.trim() ? Number(input.value) : null;
      if (updated !== null && !Number.isFinite(updated)) return;
    } else {
      updated = input.value;
    }
    if (!changedInThisFocus) {
      checkpoint();
      changedInThisFocus = true;
    }
    const selected = selectedRecord();
    if (!selected) return;
    selected.data[fieldDef.key] = updated;
    save();
    refs.validation.className = "validation";
    refs.validation.textContent = "Local draft saved · not published to game";
    // Keep focused input and caret stable; refresh only dependent listings/previews.
    renderRecords();
    renderPreview();
  });
  container.append(label, input);
  if (fieldDef.hint) container.append(createNode("small", fieldDef.hint));
  parent.append(container);
}
function renderForm() {
  const mod = currentModule();
  const record = selectedRecord();
  refs.form.replaceChildren();
  refs.add.disabled = mod.readOnly;
  refs.duplicate.disabled = !record || mod.readOnly;
  refs.del.disabled = !record || mod.readOnly;
  if (!record) {
    refs.hint.textContent = mod.readOnly ? "The admin surface requires protected server APIs." :
      "Create a new local draft or choose an existing record.";
    refs.validation.textContent = "";
    return;
  }
  refs.hint.textContent = mod.readOnly ?
    "Read-only preview; real GM operations must require MFA, RBAC and server audit." :
    "Editing local JSON only. Source format and backend validation pending.";
  refs.validation.className = "validation warn";
  refs.validation.textContent = record.data.nativeId ?
    "Local draft · native serialization and server parity unverified" :
    "Assign the original RAN ID before linking a real converter.";
  for (const f of [...COMMON_FIELDS, ...mod.fields]) {
    newInput(f, record.data, mod.readOnly, refs.form);
  }
}
function pair(label, value) {
  const row = createNode("div", undefined, "preview-pair");
  row.append(createNode("span", label), createNode("strong", String(value || "—")));
  return row;
}
function renderPreview() {
  const mod = currentModule();
  const record = selectedRecord();
  refs.preview.replaceChildren();
  const area = createNode("div", undefined, "preview-data");
  area.append(pair("Original source", mod.source));
  area.append(pair("Draft module", mod.name));
  area.append(pair("Original native ID", record && record.data.nativeId));
  area.append(pair("Editable fields", COMMON_FIELDS.length + mod.fields.length));
  area.append(pair("Records in module", currentRecords().length));
  area.append(pair("Validation", "NOT VERIFIED"));
  const warning = createNode("div", mod.id === "admin"
    ? "Admin writes are intentionally disabled. Never connect this screen directly to SQL, GM packets or production services."
    : mod.id === "vfx" || mod.id === "charfx"
      ? "No original EGP/EFFSKIN renderer is linked. A real 3D effect preview requires source format decoding, animation sockets, bgfx shaders and timed golden-frame tests."
      : "This is a metadata summary, not a faithful scene/asset visualization. Import/export only JSON drafts; a future audited converter and server workflow must validate original data.",
    "preview-notice");
  area.append(warning);
  refs.preview.append(area);
}
function render() {
  const mod = currentModule();
  refs.title.textContent = mod.name;
  refs.description.textContent = mod.description;
  refs.source.textContent = mod.source;
  refs.undo.disabled = !history.length;
  renderModules();
  renderRecords();
  renderForm();
  renderPreview();
}
function uniqueKey() {
  if (globalThis.crypto && typeof crypto.randomUUID === "function") return crypto.randomUUID();
  return "draft-" + Date.now() + "-" + Math.random().toString(36).slice(2);
}
refs.add.addEventListener("click", () => {
  const mod = currentModule();
  if (mod.readOnly) return;
  checkpoint();
  const data = { nativeId: "", name: "New " + mod.name, notes: "" };
  for (const f of mod.fields) data[f.key] = f.type === "json" ? null : "";
  const record = { _key: uniqueKey(), data };
  currentRecords().push(record);
  selectedKey = record._key;
  save();
  render();
  $("field-nativeId")?.focus();
  toast("Draft added. Enter a real native ID when available.");
});
refs.duplicate.addEventListener("click", () => {
  const record = selectedRecord();
  if (!record || currentModule().readOnly) return;
  checkpoint();
  const duplicate = clone(record);
  duplicate._key = uniqueKey();
  duplicate.data.nativeId = "";
  duplicate.data.name = (record.data.name || "Draft") + " copy";
  currentRecords().push(duplicate);
  selectedKey = duplicate._key;
  save();
  render();
  toast("Duplicated as a local draft; original ID cleared.");
});
refs.del.addEventListener("click", () => {
  const record = selectedRecord();
  if (!record || currentModule().readOnly) return;
  if (!window.confirm("Delete this local draft? Original game files are untouched.")) return;
  checkpoint();
  state.modules[moduleId] = currentRecords().filter(item => item._key !== selectedKey);
  selectedKey = null;
  save();
  render();
  toast("Local draft deleted.");
});
refs.undo.addEventListener("click", () => {
  if (!history.length) return;
  state = cleanState(JSON.parse(history.pop()));
  if (!selectedRecord()) selectedKey = null;
  save();
  render();
  toast("Previous local draft state restored.");
});
refs.reset.addEventListener("click", () => {
  if (!window.confirm("Clear ALL locally stored draft records? Export a backup first.")) return;
  checkpoint();
  state = emptyState();
  selectedKey = null;
  save();
  render();
  toast("Local drafts cleared.");
});
refs.search.addEventListener("input", renderModules);
refs.importButton.addEventListener("click", () => refs.importer.click());
refs.importer.addEventListener("change", async e => {
  const file = e.target.files && e.target.files[0];
  e.target.value = "";
  if (!file) return;
  if (file.size > MAX_IMPORT_BYTES) {
    toast("Import exceeds the 1 MiB draft-file limit.");
    return;
  }
  try {
    const parsed = JSON.parse(await file.text());
    if (parsed.format !== EXPORT_FORMAT) throw Error("Unsupported draft format.");
    const incoming = cleanState(parsed);
    if (!window.confirm("Replace current browser drafts with imported JSON?")) return;
    checkpoint();
    state = incoming;
    selectedKey = null;
    save();
    render();
    toast("Imported local drafts. No game servers or assets were changed.");
  } catch (err) {
    toast("Import failed: " + String(err.message || err));
  }
});
refs.exportButton.addEventListener("click", () => {
  const content = JSON.stringify({
    format: EXPORT_FORMAT,
    metadata: {
      advisory: "LOCAL_DRAFT_ONLY_NOT_LEGACY_DATA_NOT_SIGNED_NOT_AUTHORIZED_FOR_PUBLISH",
      exportedUtc: new Date().toISOString(),
    },
    modules: state.modules,
  }, null, 2);
  const blob = new Blob([content], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "ran-mobile-draft-" + new Date().toISOString().slice(0, 10) + ".json";
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10000);
  toast("Draft JSON exported (not compatible with original binary editors).");
});
render();
