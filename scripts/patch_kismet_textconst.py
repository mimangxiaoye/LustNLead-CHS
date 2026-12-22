import os
import re
import shutil
import sys


def replace_kismet_textconst_exact(data: bytes, src_ascii: str, trans_zh: str):
    """
    Replace UE5 Kismet bytecode EX_TextConst LocalizedText:
      0x29 0x01 0x1F <src\0> 0x1F <32-char-hex-key\0>
    with:
      0x29 0x01 0x34 <trans_zh\0 utf16le> 0x1F <adjusted-key\0>
    preserving the EXACT total byte length so zero bytecode jump offsets shift.
    """
    pat = re.compile(
        rb'\x29\x01\x1f' + re.escape(src_ascii.encode('ascii')) + rb'\x00\x1f([0-9A-F]{32})\x00'
    )
    count = 0

    def repl(m):
        nonlocal count
        orig = m.group(0)
        orig_len = len(orig)
        key = m.group(1)
        new_src = b'\x34' + (trans_zh + '\0').encode('utf-16-le')
        allowed_key_len = orig_len - 2 - len(new_src) - 1 - 1
        if allowed_key_len < 1:
            raise ValueError(
                f"Translation too long for fixed-length Kismet slot: {src_ascii!r} -> {trans_zh!r} "
                f"(allowed_key_len={allowed_key_len})"
            )
        if allowed_key_len == len(key):
            new_key = key
        elif allowed_key_len < len(key):
            new_key = key[:allowed_key_len]
        else:
            new_key = key + (b'X' * (allowed_key_len - len(key)))
        res = b'\x29\x01' + new_src + b'\x1f' + new_key + b'\x00'
        assert len(res) == orig_len
        count += 1
        return res

    return pat.sub(repl, data), count


PATCHES = {
    r'Blueprints\UI\RadialMenu\BPW_GenericWeaponEntry': [
        ('Fists', '拳头'),
    ],
    r'Blueprints\Objects\BP_OpenableDoor': [
        ('Unlocked', '已解锁'),
        ('Locked', '已锁定'),
    ],
    r'Blueprints\UI\HUD\Transaction\BPW_TransactionMenu': [
        ('Unlock Weapon', '解锁武器'),
        ('Purchase', '购买'),
        ('Curse', '诅咒'),
        ('Remove Curse', '解除诅咒'),
        ('Do you want to go through with this transaction?', '确定要完成这笔交易吗？'),
        ('Are you sure you want to remove this curse?', '确定要解除这个诅咒吗？'),
    ],
    r'Blueprints\UI\Shops\BPW_PurchaseSellButton': [
        ('Owned', '已拥有'),
        ('Sell', '出售'),
        ('Purchase', '购买'),
    ],
    r'Blueprints\UI\Shops\BPW_ShopButton': [
        ('Owned', '已拥有'),
    ],
    r'Blueprints\Objects\BP_Generator': [
        ('Refueled', '已加油'),
        ('No Fuel', '没有燃料'),
    ],
    r'Blueprints\Objects\BP_ItemAmmo': [
        ('{Ammo} Full', '{Ammo} 已满'),
    ],
    r'Blueprints\Objects\BP_ItemHealthkit': [
        ('Health Pack', '医疗包'),
    ],
    r'Blueprints\Objects\BP_DashTutorialPickup': [
        ('Dash', '冲刺'),
    ],
    r'Blueprints\Weapons\BP_BaseWeaponPickup': [
        ('{Ammo} Full', '{Ammo} 已满'),
    ],
    r'Blueprints\UI\HUD\Stats\BPW_EndStatsShowcase': [
        ('MISSION SUCCESS', '任务成功'),
    ],
    r'Blueprints\UI\HUD\BPW_WaveCounter': [
        ('WAVE {NUM}', '波次 {NUM}'),
    ],
    r'Blueprints\UI\Menu\Settings\Pages\WBP_VideoPage': [
        ('LOW', '低'),
        ('MEDIUM', '中'),
    ],
    r'Blueprints\WaveSystem\SM_WaveStates': [
        ('Stage Complete', '关卡完成'),
        ('Leave the Area.', '离开该区域。'),
        ('Find Rebby.', '找到雷比。'),
        ('Wave Complete', '波次完成'),
        ('WAVE {num}', '波次 {num}'),
        ('Try to survive', '尽力活下去'),
        ('X{NUM} Bonus. {shop}', 'X{NUM} 奖励。{shop}'),
    ],
    r'Blueprints\AI\BP_BaseEnemy': [
        ('Talk to', '对话'),
        ('Sexually Purify', '色情净化'),
    ],
    r'Blueprints\Player\BP_PlayerCharacter': [
        ('a dead man', '一个死人'),
        ('a gamer', '游戏玩家'),
        ('that guy', '那家伙'),
        ('your worst enemy', '你最大的敌人'),
        ('stupidity', '蠢货行为'),
        ('yourself', '你自己'),
    ],
    r'Blueprints\UI\TravelMenu\BPW_TravelMenu': [
        ('REBBY', '丽贝'),
        ('RICHARD', '理查德'),
    ],
    r'Animations\Boss_Entrances\VampireQueen\BossIntro_VQ': [
        ('Vampire Queen', '吸血鬼女王'),
    ],
    r'Animations\Cinematics\Intro\Cut_IntroFull': [
        ('Rocky Hollow', '洛基山谷'),
        ('Find a road', '找到一条路'),
    ],
    r'Animations\Cinematics\Intro_RebRup\Cut_FullRupRebIntro': [
        ("...It's time to pay the piper...", '……是时候算总账了……'),
    ],
    r'Maps\Levels\IntroMap': [
        ('Reload', '换弹'),
        ('Melee', '近战'),
        ('Survive', '活下去'),
        ('Fight off the strange female creature', '击退奇怪的女性生物'),
    ],
}


def main():
    if len(sys.argv) != 3:
        print("Usage: python patch_kismet_textconst.py <legacy_content_dir> <mod_content_dir>")
        sys.exit(1)

    legacy_root, mod_root = sys.argv[1], sys.argv[2]
    total_files = 0
    total_reps = 0

    for rel_base, items in PATCHES.items():
        uexp_rel = rel_base + '.uexp'
        in_uasset = None
        out_uasset = None
        for ext in ('.uasset', '.umap'):
            cand_mod = os.path.join(mod_root, rel_base + ext)
            cand_leg = os.path.join(legacy_root, rel_base + ext)
            if os.path.exists(cand_mod):
                in_uasset = cand_mod
                out_uasset = cand_mod
                break
            if os.path.exists(cand_leg):
                in_uasset = cand_leg
                out_uasset = cand_mod
                break
        in_uexp = os.path.join(mod_root, uexp_rel)
        if not os.path.exists(in_uexp):
            in_uexp = os.path.join(legacy_root, uexp_rel)

        out_uexp = os.path.join(mod_root, uexp_rel)

        with open(in_uexp, 'rb') as f:
            data = f.read()
        orig_len = len(data)
        file_reps = 0
        for src, tr in items:
            data, c = replace_kismet_textconst_exact(data, src, tr)
            if c:
                print(f"  [{os.path.basename(rel_base)}] '{src}' -> '{tr}' (x{c})")
                file_reps += c

        assert len(data) == orig_len
        if file_reps > 0:
            os.makedirs(os.path.dirname(out_uexp), exist_ok=True)
            if not os.path.exists(out_uasset):
                shutil.copy2(in_uasset, out_uasset)
            with open(out_uexp, 'wb') as f:
                f.write(data)
            total_files += 1
            total_reps += file_reps

    print(f"DONE: {total_files} files patched, {total_reps} Kismet EX_TextConst strings replaced.")


if __name__ == '__main__':
    main()
