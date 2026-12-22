import pathlib, struct

work = pathlib.Path(r"C:\Users\hanji\.gemini\antigravity\brain\e738a332-bd79-4f8b-a5af-909f806a95a8\scratch\work")
leg_root = work / "legacy_ue56" / "LustNLead" / "Content"
mod_root = work / "mod_chs_ue56" / "LustNLead" / "Content"

def patch_getainame(rel_base, old_str, new_str, known_size, known_off):
    ua_path = mod_root / (rel_base + ".uasset")
    ue_path = mod_root / (rel_base + ".uexp")
    # Always start from legacy for clean idempotent patch? Wait: mod_chs_ue56 already has uasset_tool's FText patches in BP_Rupert etc.
    ua = bytearray(ua_path.read_bytes())
    ue = bytearray(ue_path.read_bytes())

    old_b = b"\x1f" + old_str.encode("ascii") + b"\x00"
    new_b = b"\x34" + (new_str + "\x00").encode("utf-16-le")
    delta = len(new_b) - len(old_b)

    # Check if already patched
    if old_b not in ue and new_b in ue:
        print(f"SKIP already patched: {rel_base}")
        return False

    print(f"\n=== Patching {rel_base}: {old_str!r} ({len(old_b)}B) -> {new_str!r} ({len(new_b)}B), delta={delta:+d} ===")
    ua_len = len(ua)
    ue_len = len(ue)
    exp_start = known_off - ua_len
    exp_chunk = ue[exp_start:exp_start + known_size]

    # Locate old_b inside exp_chunk
    str_pos_in_exp = exp_chunk.find(old_b)
    if str_pos_in_exp == -1:
        raise RuntimeError(f"Could not find {old_b!r} in GetAIName export of {rel_base}")
    str_pos = exp_start + str_pos_in_exp

    # Locate disk_size & mem_size inside exp_chunk (right before 0x0f EX_Let)
    let_pos = exp_chunk.find(b"\x0f\x01\x00\x00\x00")
    if let_pos < 8:
        raise RuntimeError(f"Could not find EX_Let in GetAIName export of {rel_base}")
    mem_sz_off = exp_start + let_pos - 8
    disk_sz_off = exp_start + let_pos - 4
    mem_sz = struct.unpack_from("<I", ue, mem_sz_off)[0]
    disk_sz = struct.unpack_from("<I", ue, disk_sz_off)[0]
    # Verify disk_sz matches distance from 0x0f to 0x53 (EX_EndOfScript)
    end_script = exp_chunk.find(b"\x53", let_pos)
    actual_disk_sz = end_script - let_pos + 1
    print(f"  mem_sz={mem_sz}, disk_sz={disk_sz}, actual_disk_sz={actual_disk_sz}")
    assert disk_sz == actual_disk_sz, f"Mismatch: {disk_sz} != {actual_disk_sz}"

    # Verify ExportMap entry in uasset
    idx_sz = ua.find(struct.pack("<q", known_size))
    idx_off = ua.find(struct.pack("<q", known_off))
    assert idx_sz != -1 and idx_off == idx_sz + 8, f"Unexpected ExportMap layout: idx_sz={idx_sz}, idx_off={idx_off}"
    # Verify BulkDataStartOffset in uasset
    old_bulk = ua_len + ue_len - 4
    idx_bulk = ua.find(struct.pack("<q", old_bulk))
    assert idx_bulk != -1, f"Could not find BulkDataStartOffset={old_bulk} in uasset"
    print(f"  uasset ExportMap: SerialSize@{idx_sz:#x}, SerialOffset@{idx_off:#x}, BulkDataStartOffset@{idx_bulk:#x}={old_bulk}")

    # Patch uexp
    if delta != 0:
        struct.pack_into("<I", ue, mem_sz_off, mem_sz + delta)
        struct.pack_into("<I", ue, disk_sz_off, disk_sz + delta)
    ue_new = ue[:str_pos] + new_b + ue[str_pos + len(old_b):]
    assert len(ue_new) == ue_len + delta

    # Patch uasset if delta != 0
    if delta != 0:
        # Read ExportMapOffset & ExportCount to update all exports cleanly
        # In UE5 ExportMap, stride is constant; let's scan using known_off & known_size neighborhood
        # Find ExportCount & ExportOffset from header:
        export_count = struct.unpack_from("<I", ua, 0x38)[0] if len(ua) > 0x40 else 0
        # Safer: locate ExportMap start by checking stride around idx_sz
        # In UE5.6 FObjectExport size is usually 0x60 (96) or 0x68 (104) or 0x70 (112)
        # Check which int64 pairs (SerialSize, SerialOffset) form a contiguous valid chain!
        def check_stride(stride):
            # Walk back from idx_sz
            entries = []
            # Find first entry
            p = idx_sz
            while p - stride >= 0x100:
                sz = struct.unpack_from("<q", ua, p - stride)[0]
                off = struct.unpack_from("<q", ua, p - stride + 8)[0]
                if 0 < sz < 500000 and ua_len <= off < ua_len + ue_len:
                    p -= stride
                else:
                    break
            first = p
            # Walk forward from first
            prev_end = ua_len
            while p + 16 <= len(ua):
                sz = struct.unpack_from("<q", ua, p)[0]
                off = struct.unpack_from("<q", ua, p + 8)[0]
                if off == prev_end and 0 < sz < 500000:
                    entries.append((p, sz, off))
                    prev_end += sz
                    p += stride
                else:
                    break
            if prev_end == ua_len + ue_len - 4:
                return entries
            return None

        found_entries = None
        found_stride = None
        for st in range(80, 144, 4):
            res = check_stride(st)
            if res:
                found_entries = res
                found_stride = st
                break
        assert found_entries is not None, "Could not locate contiguous ExportMap chain!"
        print(f"  Found {len(found_entries)} exports with stride={found_stride}")
        for ep, esz, eoff in found_entries:
            if eoff == known_off:
                struct.pack_into("<q", ua, ep, esz + delta)
                print(f"    Update target export @{ep:#x}: size {esz} -> {esz + delta}")
            elif eoff > known_off:
                struct.pack_into("<q", ua, ep + 8, eoff + delta)
                print(f"    Shift later export   @{ep+8:#x}: off  {eoff} -> {eoff + delta}")
        # Update BulkDataStartOffset
        struct.pack_into("<q", ua, idx_bulk, old_bulk + delta)
        print(f"  Update BulkDataStartOffset: {old_bulk} -> {old_bulk + delta}")

    ua_path.write_bytes(ua)
    ue_path.write_bytes(ue_new)
    print(f"  SAVED {rel_base}: uexp {ue_len} -> {len(ue_new)}")
    return True

targets = [
    (r"Blueprints\AI\BP_Rupert", "Rupert", "鲁珀特", 130, 9317),
    (r"Blueprints\AI\BP_RichardChar", "Rupert", "鲁珀特", 130, 10638),
    (r"Blueprints\AI\BP_ExecutionerEnemy", "an Executioner", "处刑者", 138, 13969),
    (r"Blueprints\AI\BP_Necromancer", "a Necromancer", "死灵法师", 137, 8285),
    (r"Blueprints\AI\BP_WarriorEnemy", "a Warrior", "战士", 133, 8376),
]

for args in targets:
    patch_getainame(*args)
