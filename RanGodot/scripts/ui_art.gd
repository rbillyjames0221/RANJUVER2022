extends RefCounted
## Original atlas artwork shared by the data-bound windows.
static var _sheets: Dictionary = {}


static func number(value: Variant) -> String:
    if value is float and is_finite(value) and value == floor(value):
        return str(int(value))
    return str(value)


static func catalog() -> Node:
    var tree := Engine.get_main_loop() as SceneTree
    return tree.root.get_node_or_null("AssetCatalog") if tree else null


static func style(control_id: String, fallback: Color = Color("1d2734")) -> StyleBox:
    var source := catalog()
    var texture: Texture2D = source.icon(control_id) if source else null
    if texture:
        var box := StyleBoxTexture.new()
        box.texture = texture
        return box
    var box := StyleBoxFlat.new()
    box.bg_color = fallback
    box.border_color = Color("53677b")
    box.set_border_width_all(1)
    return box


static func item_icon(row: Dictionary) -> Texture2D:
    if row.has("icon_id"):
        var source := catalog()
        return source.icon(str(row.icon_id)) if source else null
    var crop: Variant = row.get("icon", {})
    if not crop is Dictionary or crop.is_empty():
        return null
    var path := str(crop.get("path", crop.get("sheet", ""))).replace("\\", "/")
    if path.is_empty() or ".." in path or (":" in path and not path.begins_with("res://generated/")):
        return null
    if not path.begins_with("res://generated/"):
        path = "res://generated/" + path
    if not _sheets.has(path):
        if not ResourceLoader.exists(path):
            return null
        var loaded: Resource = load(path)
        if not loaded is Texture2D:
            return null
        _sheets[path] = loaded
    var sheet: Texture2D = _sheets[path]
    var region := Rect2(float(crop.get("x", 0)), float(crop.get("y", 0)),
        float(crop.get("w", sheet.get_width())), float(crop.get("h", sheet.get_height())))
    if region.position.x < 0 or region.position.y < 0 or region.size.x <= 0 or region.size.y <= 0 or region.end.x > sheet.get_width() or region.end.y > sheet.get_height():
        return null
    var atlas := AtlasTexture.new()
    atlas.atlas = sheet
    atlas.region = region
    atlas.filter_clip = true
    return atlas


static func item_text(row: Dictionary) -> String:
    if row.is_empty():
        return "Empty slot"
    var lines := PackedStringArray([str(row.get("name", "Item %d" % int(row.get("native_id", 0))))])
    var description := str(row.get("description", "")).strip_edges()
    if not description.is_empty():
        lines.append(description)
    if int(row.get("count", 1)) > 1:
        lines.append("Quantity: %d" % int(row.count))
    lines.append("Size: %d × %d" % [int(row.get("width", 1)), int(row.get("height", 1))])
    if int(row.get("min_level", 0)) > 0:
        lines.append("Required level: %d" % int(row.min_level))
    if not str(row.get("category", "")).is_empty():
        lines.append(str(row.category))
    for key: String in ["damage", "defense", "price", "buy_price", "sell_price"]:
        if row.has(key):
            lines.append(key.capitalize() + ": " + number(row[key]))
    var requirements: Dictionary = row.get("required_stats", {})
    for key: String in requirements:
        if int(requirements[key]) > 0:
            lines.append(key.capitalize() + " required: " + number(requirements[key]))
    return "\n".join(lines)
