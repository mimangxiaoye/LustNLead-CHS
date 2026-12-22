import pathlib, struct

work = pathlib.Path(r"C:\Users\hanji\.gemini\antigravity\brain\e738a332-bd79-4f8b-a5af-909f806a95a8\scratch\work")
mod_root = work / "mod_chs_ue56" / "LustNLead" / "Content"

def patch_getainame(rel_base, old_str, new_str, known_size, known_off):
    ua_path = mod_root / (rel_base + ".uasset")
    ue_path = mod_root / (rel_base + ".uexp")
    ua = bytearray(ua_path.read_bytes())
    ue = bytearray(ue_path.read_bytes())

    old_b = b"\x1f" + old_str.encode("ascii") + b"\x00"
    new_b = b"\x34" + (new_str + "\x00").encode("utf-16-le")
    delta = len(new_b) - len(old_b)

    if old_b not in ue and new_b in ue:
        print(f"SKIP already patched: {rel_base}")
        return False

    print(f"\n=== Patching {rel_base}: {old_str!r} ({len(old_b)}B) -> {new_str!r} ({len(new_b)}B), delta={delta:+d} ===")
    ua_len = len(ua)
    ue_len = len(ue)
    exp_start = known_off - ua_len
    exp_chunk = ue[exp_start:exp_start + known_size]

    str_pos_in_exp = exp_chunk.find(old_b)
    if str_pos_in_exp == -1:
        raise RuntimeError(f"Could not find {old_b!r} in GetAIName export of {rel_base}")
    str_pos = exp_start + str_pos_in_exp

    let_pos = exp_chunk.find(b"\x0f\x01\x00\x00\x00")
    mem_sz_off = exp_start + let_pos - 8
    disk_sz_off = exp_start + let_pos - 4
    mem_sz = struct.unpack_from("<I", ue, mem_sz_off)[0]
    disk_sz = struct.unpack_from("<I", ue, disk_sz_off)[0]
    end_script = exp_chunk.find(b"\x53", let_pos)
    actual_disk_sz = end_script - let_pos + 1
    assert disk_sz == actual_disk_sz, f"Mismatch: {disk_sz} != {actual_disk_sz}"

    pair = struct.pack("<qq", known_size, known_off)
    idx_sz = ua.find(pair)
    assert idx_sz != -1, f"Could not find ExportMap pair ({known_size}, {known_off})"

    old_bulk = ua_len + ue_len - 4
    idx_bulk = ua.find(struct.pack("<q", old_bulk))
    assert idx_bulk != -1, f"Could not find BulkDataStartOffset={old_bulk}"

    if delta != 0:
        struct.pack_into("<I", ue, mem_sz_off, mem_sz + delta)
        struct.pack_into("<I", ue, disk_sz_off, disk_sz + delta)
    ue_new = ue[:str_pos] + new_b + ue[str_pos + len(old_b):]

    if delta != 0:
        stride = 96
        p = idx_sz
        while p - stride >= 0x100:
            sz = struct.unpack_from("<q", ua, p - stride)[0]
            off = struct.unpack_from("<q", ua, p - stride + 8)[0]
            if 0 < sz < 500000 and ua_len <= off < ua_len + ue_len:
                p -= stride
            else:
                break
        prev_end = ua_len
        entries = []
        while p + 16 <= len(ua):
            sz = struct.unpack_from("<q", ua, p)[0]
            off = struct.unpack_from("<q", ua, p + 8)[0]
            if off == prev_end and 0 < sz < 500000:
                entries.append((p, sz, off))
                prev_end += sz
                p += stride
            else:
                break
        assert prev_end == ua_len + ue_len - 4, f"Chain mismatch: {prev_end} != {ua_len + ue_len - 4}"
        for ep, esz, eoff in entries:
            if eoff == known_off:
                struct.pack_into("<q", ua, ep, esz + delta)
            elif eoff > known_off:
                struct.pack_into("<q", ua, ep + 8, eoff + delta)
        struct.pack_into("<q", ua, idx_bulk, old_bulk + delta)

    ua_path.write_bytes(ua)
    ue_path.write_bytes(ue_new)
    print(f"  SAVED {rel_base}: uexp {ue_len} -> {len(ue_new)}, BulkData {old_bulk} -> {old_bulk + delta}")

for args in [
    (r"Blueprints\AI\BP_ExecutionerEnemy", "an Executioner", "处刑者", 138, 13969),
    (r"Blueprints\AI\BP_Necromancer", "a Necromancer", "死灵法师", 137, 8285),
    (r"Blueprints\AI\BP_WarriorEnemy", "a Warrior", "战士", 133, 8376),
]:
    patch_getainame(*args)
