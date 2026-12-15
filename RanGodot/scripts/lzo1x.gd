extends RefCounted
## LZO1X blocks used by MinLzo.cpp. A zero-length return always means reject.
## The native receive buffer is smaller than the minimum M4 match distance.
const LIMIT := 6144

static func decode(src: PackedByteArray) -> PackedByteArray:
    var result := PackedByteArray()
    var invalid := PackedByteArray()
    if src.size() < 4 or src.size() > LIMIT:
        return invalid
    var pos := 0
    var state := 0
    while pos < src.size():
        var op := int(src[pos])
        pos += 1
        var distance := 0
        var length := 0
        var following := 0
        if pos == 1 and op > 17:
            following = op - 17
        elif op >= 64:
            if pos >= src.size():
                return invalid
            length = (op >> 5) + 1
            distance = 1 + ((op >> 2) & 7) + (int(src[pos]) << 3)
            pos += 1
            following = op & 3
        elif op >= 32 or (op < 16 and state == 0):
            var count := op & 31
            if count == 0:
                count = 31 if op >= 32 else 15
                while pos < src.size() and src[pos] == 0:
                    pos += 1
                    count += 255
                    if count > LIMIT:
                        return invalid
                if pos >= src.size():
                    return invalid
                count += src[pos]
                pos += 1
            if op >= 32:
                if pos + 2 > src.size():
                    return invalid
                var encoded := src.decode_u16(pos)
                pos += 2
                distance = 1 + (encoded >> 2)
                length = count + 2
                following = encoded & 3
            else:
                following = count + 3
        elif op >= 16:
            if op == 17 and pos + 2 == src.size() and src.decode_u16(pos) == 0:
                return result
            return invalid
        else:
            if pos >= src.size():
                return invalid
            distance = (2049 if state == 4 else 1) + (op >> 2) + (int(src[pos]) << 2)
            length = 3 if state == 4 else 2
            following = op & 3
            pos += 1
        if distance > result.size() or result.size() + length + following > LIMIT or pos + following > src.size():
            return invalid
        for i in range(length):
            result.append(result[result.size() - distance])
        if following:
            result.append_array(src.slice(pos, pos + following))
            pos += following
        state = mini(following, 4)
    return invalid
