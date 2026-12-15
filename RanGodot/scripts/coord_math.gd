class_name RanCoordinateMath
extends RefCounted
## PROVISIONAL matrix from docs/godotport/04, NOT approved until original
## .wld/.x + editor golden fixtures prove orientation, scale and winding.

const REFLECTION := Basis(Vector3.RIGHT, Vector3.UP, Vector3(0, 0, -1))


static func position_to_godot(legacy_position: Vector3, units_to_meters: float) -> Vector3:
    assert(units_to_meters > 0.0)
    return (REFLECTION * legacy_position) * units_to_meters


static func direction_to_godot(direction: Vector3) -> Vector3:
    return (REFLECTION * direction).normalized()


static func orientation_to_godot(legacy_basis: Basis) -> Basis:
    return REFLECTION * legacy_basis * REFLECTION.inverse()


static func triangle_indices_to_godot(a: int, b: int, c: int) -> PackedInt32Array:
    return PackedInt32Array([a, c, b])


static func atlas_uv(rect: Rect2, size: Vector2) -> Rect2:
    assert(size.x > 0.0 and size.y > 0.0)
    return Rect2((rect.position + Vector2(0.25, 0.25)) / size, rect.size / size)


static func inventory_overlap(a: Rect2i, b: Rect2i) -> bool:
    # Half-open [x,x+w) and [y,y+h), based on original GLInventory.
    return a.position.x < b.end.x and a.end.x > b.position.x and \
        a.position.y < b.end.y and a.end.y > b.position.y
