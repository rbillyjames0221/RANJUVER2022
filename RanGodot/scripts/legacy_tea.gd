extends RefCounted
## Exact legacy minTea field transform, NOT a modern transport security layer.
## Source: RanSource/Lib_Network/minTea.cpp (32-bit UINT, little endian).
const MASK := 0xffffffff
const DELTA := 0x9e3779b9
const KEY := [0x76657453, 0x53206e65, 0x61676165, 0x654e206c]


static func _mix(z: int, y: int, total: int, p: int, e: int) -> int:
    # UINT overflow happens before XOR in the original expression.
    var a := ((z >> 5 ^ (y << 2 & MASK)) + (y >> 3 ^ (z << 4 & MASK))) & MASK
    var b: int = ((total ^ y) + (KEY[(p & 3) ^ e] ^ z)) & MASK
    return a ^ b


static func transform(bytes: PackedByteArray, decrypt: bool = false) -> PackedByteArray:
    if bytes.size() < 8 or bytes.size() % 4 != 0 or bytes.size() > 6144:
        return PackedByteArray()
    var words: Array[int] = []
    for offset in range(0, bytes.size(), 4):
        words.append(bytes.decode_u32(offset))
    var n := words.size()
    var rounds := 6 + int(52.0 / n)
    var z := words[n - 1]
    var y := words[0]
    var total := (rounds * DELTA) & MASK if decrypt else 0
    for _round in rounds:
        if not decrypt:
            total = (total + DELTA) & MASK
        var e := (total >> 2) & 3
        if decrypt:
            for p in range(n - 1, 0, -1):
                z = words[p - 1]
                y = (words[p] - _mix(z, y, total, p, e)) & MASK
                words[p] = y
            z = words[n - 1]
            y = (words[0] - _mix(z, y, total, 0, e)) & MASK
            words[0] = y
            total = (total - DELTA) & MASK
        else:
            for p in range(n - 1):
                y = words[p + 1]
                z = (words[p] + _mix(z, y, total, p, e)) & MASK
                words[p] = z
            y = words[0]
            z = (words[n - 1] + _mix(z, y, total, n - 1, e)) & MASK
            words[n - 1] = z
    var output := PackedByteArray()
    output.resize(bytes.size())
    for i in n:
        output.encode_u32(i * 4, words[i])
    return output


static func encrypt_field(plain: PackedByteArray, capacity: int) -> PackedByteArray:
    if capacity < 1 or capacity > 1024 or plain.size() >= capacity or plain.has(0):
        return PackedByteArray()
    var fixed := plain.duplicate()
    fixed.resize(capacity)
    return encrypt_fixed(fixed)


static func encrypt_fixed(fixed: PackedByteArray) -> PackedByteArray:
    var capacity := fixed.size()
    if capacity < 1 or capacity > 1024:
        return PackedByteArray()
    var significant := capacity
    while significant > 0 and fixed[significant - 1] == 0:
        significant -= 1
    var padded := fixed.slice(0, significant)
    padded.resize(maxi(8, int((significant + 3) / 4.0) * 4))
    # The native wrapper returns false without touching szData when encrypted
    # bytes plus the terminator exceed its capacity. SndLogin ignores that
    # return value: the seven-byte random-password field remains plaintext.
    if padded.size() + 1 > capacity:
        return fixed.duplicate()
    fixed = fixed.duplicate()
    var encrypted := transform(padded)
    for i in encrypted.size():
        fixed[i] = encrypted[i]
    fixed[encrypted.size()] = 0
    return fixed
