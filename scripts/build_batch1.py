import json
import os

work = r"C:\Users\hanji\.gemini\antigravity\brain\e738a332-bd79-4f8b-a5af-909f806a95a8\scratch\work"
ft = json.load(open(os.path.join(work, "ftexts.json"), encoding="utf-8"))
extra_ui = json.load(open(os.path.join(work, "extra_ui_strings.json"), encoding="utf-8"))

# Translation map by (file, orig) or global orig for UI/Batch1
# Using (file, orig) or key-based ensures exactness.
# Let's define per-file or global translations carefully.

GLOBAL_UI = {
    # Common UI / Buttons
    "Continue": "继续",
    "Quit": "退出",
    "Retry": "重试",
    "Resume": "继续游戏",
    "Settings": "设置",
    "Credits": "制作人员",
    "Start": "开始游戏",
    "BACK": "返回",
    "RESET": "重置",
    "CANCEL": "取消",
    "KEEP ALL": "全部保留",
    "REPLACE": "替换",
    "Accept": "接受",
    "Decline": "拒绝",
    "Purchase": "购买",
    "Shop": "商店",
    "Open": "打开",
    "Close": "关闭",
    "Pick up": "拾取",
    "Pick Up": "拾取",
    "Use": "使用",
    "Turn On": "开启",
    "SKIP": "跳过",
    "Saving...": "保存中...",
    "None": "无",
    "Nothing Selected.": "未选择。",

    # Settings Tabs
    "GAME": "游戏",
    "VIDEO": "视频",
    "AUDIO": "音频",
    "CONTROLLER": "手柄",
    "KEYBOARD / MOUSE": "键鼠",

    # Settings Common Values
    "LOW": "低",
    "MEDIUM": "中",
    "HIGH": "高",
    "EPIC": "极高",
    "OFF": "关",
    "NONE": "无",
    "AUTO": "自动",
    "MANUAL": "手动",
    "DISABLED": "禁用",
    "ENABLED": "启用",
    "WINDOWED": "窗口化",
    "BORDERLESS": "无边框窗口",
    "FULLSCREEN": "全屏",
    "SMALL": "小",
    "LARGE": "大",
    "SILENT": "静音",
    "NOISES ONLY": "仅音效/喘息",
    "MODERATE": "适中",
    "CHATTY": "话痨",
    "NO GORE": "无血腥",
    "BLOOD": "仅血液",
    "WOUNDS": "伤口",
    "FULL": "完整",
    "Insane": "疯狂",
    "Easy": "简单",
    "Normal": "普通",
    "Hard": "困难",
    "DIFFICULTY": "难度",
    "Difficulty": "难度",

    # Settings Categories
    "BASIC": "基础",
    "MOVEMENT": "移动",
    "WEAPONS": "武器",
    "INTERACTIONS": "互动",
    "OPTIONS": "选项",
    "GAMEPLAY": "玩法",
    "CONTENT": "内容",
    "DISPLAY": "显示",
    "RENDERING": "渲染",
    "GRAPHICS": "画质",
    "VOICE/DIALOGUE": "语音/对话",

    # Audio Page
    "MASTER": "主音量",
    "MUSIC": "音乐",
    "SOUND EFFECTS": "音效",
    "DISPLAY SUBTITLES": "显示字幕",
    "MALE VOICE": "男性语音",
    "FEMALE VOICE": "女性语音",
    "SUBTITLE SIZE": "字幕大小",
    "PLAYER VOICE": "主角语音",
    "VOICE": "语音",
    "USER INTERFACE": "界面音效",

    # Game Page
    "TOGGLE CROUCH": "切换蹲伏",
    "TOGGLE AIM": "切换瞄准",
    "HITMARKERS": "命中提示",
    "CUTSCENE COSMETICS": "过场外观",
    "INVERT AIM": "反转瞄准Y轴",
    "CORPSE LINGER": "尸体保留时间",
    "ALTERNATIVE HEART": "写实心脏",
    "SHOW BLOOD": "显示血液",
    "GORE LEVEL": "血腥程度",
    "SEX LIGHT": "性爱打光",
    "CAMERA SWAY": "镜头晃动",
    "SEX BUTTON UI": "性爱按键提示",
    "TUTORIALS": "教程弹窗",

    # Video Page
    "POST-PROCESSING": "后期处理",
    "RESOLUTION": "分辨率",
    "ANTI-ALIASING": "抗锯齿",
    "FIELD OF VIEW": "视野 (FOV)",
    "OVERALL QUALITY": "整体画质",
    "GLOBAL ILLUMINATION": "全局光照",
    "REFLECTIONS": "反射",
    "SHADING": "着色",
    "WINDOW MODE": "窗口模式",
    "VIRTUAL SHADOW MAPS": "虚拟阴影贴图",
    "LUMEN REFLECTIONS": "Lumen 反射",
    "LUMEN GLOBAL ILLUMINATION": "Lumen 全局光照",
    "FOLIAGE": "植被",
    "ANTI-ALIASING METHOD": "抗锯齿模式",
    "CONTRAST": "对比度",
    "BRIGHTNESS": "亮度",
    "VERTICAL SYNC": "垂直同步",
    "GAMMA": "伽马值",
    "RENDER SCALE": "渲染比例",
    "TEXTURE FILTERING": "纹理过滤",
    "TEXTURE MIP BIAS": "纹理 Mip 偏移",
    "HAIR DITHERING": "毛发抖动平滑",
    "FILM GRAIN": "胶片颗粒",
    "VIEW DISTANCE": "视距",
    "SHADOWS": "阴影",
    "TEXTURES": "纹理",
    "EFFECTS": "特效",
    "MOTION BLUR": "动态模糊",
    "BLOOM": "泛光",
    "MAX FRAMERATE": "最大帧率",

    # Controls / Keybinds
    "MOVE FORWARD": "向前移动",
    "MOVE BACKWARD": "向后移动",
    "MOVE LEFT": "向左移动",
    "MOVE RIGHT": "向右移动",
    "LOOK UP": "视角上移",
    "LOOK DOWN": "视角下移",
    "LOOK LEFT": "视角左移",
    "LOOK RIGHT": "视角右移",
    "JUMP": "跳跃",
    "CROUCH": "蹲伏",
    "DASH": "冲刺",
    "ATTACK": "攻击",
    "AIM": "瞄准",
    "RELOAD": "装弹",
    "MELEE": "近战",
    "INTERACT": "互动",
    "DROP WEAPON": "丢弃武器",
    "SPECIAL ARTIFACT": "特殊神器",
    "SPECIAL ACTION": "特殊动作",
    "MID-GAME MENU": "暂停菜单",
    "PREVIOUS STAGE": "上一阶段",
    "NEXT STAGE": "下一阶段",
    "TOGGLE PERSPECTIVE": "切换视角",
    "ZOOM IN": "放大",
    "ZOOM OUT": "缩小",
    "PREVIOUS WEAPON": "上一把武器",
    "NEXT WEAPON": "下一把武器",
    "WEAPON SELECT": "武器轮盘",
    "BUTTON ICONS": "按键图标",
    "LOOK SENSITIVITY": "视角灵敏度",
    "MOUSE SMOOTHING": "鼠标平滑",
    "Sensitivity to apply to the input when looking with controller": "使用手柄控制视角时的输入灵敏度",
    "Sensitivity to apply to the input when looking with mouse or keyboard": "使用鼠标或键盘控制视角时的输入灵敏度",
    "MAPPING CONFLICT": "按键冲突",
    '<input key="{key}"/> is already bound to:': '<input key="{key}"/> 已绑定至：',
    "Description text will appear here when a setting is focused.": "选中设置项时，此处将显示详细说明。",
    "Setting Name": "设置名称",
    "PRESS": "请按键",

    # Sex Button List
    "Next Stage": "下一阶段",
    "Previous Stage": "上一阶段",
    "Toggle Perspective": "切换视角",
    "Zoom-In": "放大",
    "Zoom-Out": "缩小",

    # HUD / Transaction / Shop / Travel
    "Next": "下一步",
    "BOSS": "首领",
    "Wave 1": "第 1 波",
    "New Objective": "新目标",
    "Fragments": "碎片",
    "Reroll": "刷新",
    "Rerolls:": "刷新次数：",
    "Rerolls: ": "刷新次数：",
    "Items": "物品",
    "Weapon Name": "武器名称",
    "Do you want to go through with this transaction?": "确定要进行此交易吗？",
    "Transaction": "交易确认",
    "Exit to Menu": "返回主菜单",
    "Hide Stats": "隐藏统计",
    "Show Stats": "显示统计",
    "Restart": "重新开始",
    "Return to Saloon": "返回酒馆",
    "You were killed by ": "你被击杀了：",
    "Monster": "怪物",
    "DEAD AGAIN": "再度阵亡",
    "Medals": "勋章",
    "Title": "称号",
    "Score": "评分",
    "Stats": "统计",
    "Newfield Chits": "纽菲尔德代币",
    "Inventory": "物品栏",
    "Travel": "出发",
    "Loadout": "装备配置",
    "Cosmetics": "外观",
    "Statistics": "数据统计",
    "RICHARD": "理查德",
    "Value": "数值",
    "Starting Weapon": "初始武器",
    "Artifacts": "神器",
    "Special Artifact": "特殊神器",
    "Character Skins": "角色皮肤",
}

PER_FILE = {
    "Blueprints/UI/BPW_VersionNumber": {
        "Lust & Lead Version Number 0.0.1b Alpha Supporter Build - 12/10/2026": "Lust & Lead Version Number 0.0.1b Alpha Supporter Build - 12/10/2026 社区中文翻译补丁 by 迷茫小业 制作"
    },
    "Blueprints/UI/Menu/BPW_MenuVersion": {
        "Version 0.0.1b Alpha Supporter Build - 12/10/2026": "v0.0.1b Alpha 支持者测试版 - 2026/12/10 社区中文翻译补丁 by 迷茫小业 制作"
    },
    "Blueprints/UI/Menu/BPW_MOTD": {
        "KNOWN ISSUES": "已知问题",
        "Introduction and Changelog": "简介与更新日志",
        "Version 0.0.1b": "版本 0.0.1b",
        "Lust & Lead Version 0.0.1 Supporter Alpha": "Lust & Lead v0.0.1 支持者 Alpha 版",
        "CHANGELOG": "更新日志",
        "Hello! Welcome to the Alpha version of Lust & Lead! This is an early work-in-progress build intended for supporters on either my Patreon or SubscribeStar. If you've somehow managed to get your hands on it without supporting me on either then... welcome! I hope you like what you see and consider supporting me in the future.\r\n\r\nAs this is an Alpha build, expect bugs, unfinished content, balancing issues and general jank. The game is not yet feature-complete and everything you see is subject to change. If you'd like to discuss the game, report bugs or offer feedback, feel free to join my Discord server and make use of the #lustnlead-discussion and #lustnlead-feedback channels. I hope you enjoy your time with this early slice of the game!":
            "你好！欢迎来到《Lust & Lead》的 Alpha 测试版！这是一个面向 Patreon 和 SubscribeStar 支持者的早期开发中版本。如果你在没有赞助的情况下设法拿到了这个版本……那也欢迎！希望你喜欢这里的内容，并在未来考虑支持我。\r\n\r\n由于这是 Alpha 版本，请做好心理准备，可能会遇到 Bug、未完成内容、平衡性问题和各种小瑕疵。游戏功能尚未完善，目前看到的一切都可能调整。如果你想讨论游戏、汇报 Bug 或提供反馈，欢迎加入我的 Discord 服务器并在 #lustnlead-discussion 和 #lustnlead-feedback 频道留言。祝你在这个早期版本中玩得开心！",
        "-UI elements can appear in cutscenes\r\n-Placeholder Shotgun and only buckshot appears on the ammo HUD\r\n-Enemies can sometimes get lost or stuck (especially the boss and especially on lampposts)\r\n-Music can drown out voice lines from enemies\r\n-Jiggle physics are a bit overtuned":
            "- 过场动画中偶尔会出现 UI 元素\r\n- 霰弹枪为占位模型，且弹药 HUD 上仅显示鹿弹\r\n- 敌人有时会迷路或卡住（尤其是 Boss，容易卡在路灯柱上）\r\n- 背景音乐可能会盖过敌人的语音\r\n- 物理抖动效果目前调得有点过头",
        "-Tutorial windows now feature videos instead of static images\r\n-Added a jump prompt at the broken bridge in the prologue\r\n-Added a tutorial explaining destructible crates\r\n-Added a 1-second grace period after purification\r\n-Dashing now preserves some (25%) horizontal momentum (experimental)\r\n-Fixed dashing on slopes\r\n-Fixed punching becoming unresponsive after purification\r\n-Set the default FPS limit to 60\r\n-Removed the \"Epic\" gore option\r\n-Removed keybinding conflict confirmation window\r\n-Fixed Gamma, Brightness and Contrast settings\r\n-Fixed the pov toggle breaking after purification\r\n-Fixed medkits being labelled as cash\r\n-Fixed interacting with NPCs that have no dialogue asset\r\n-Fixed mouse cursor disappearing after opening and closing the menu during dialogue\r\n-Added option to turn off hitmarkers\r\n-Added option to turn off tutorial screens\r\n-Potential fix for money counter rolling into the negatives\r\n-Mantling on walls is now easier\r\n-Ammo icons added\r\n-Some pickup sounds added\r\n-Added Hard Mode (experimental)\r\n-Grenade Launcher now costs $500\r\n-Assault Rifle damage buffed\r\n-You now earn less or more chits based on the selected difficulty\r\n-Disabled Mouse Smoothing and added an option to turn it back on in the settings menu\r\n-Fixed \"Sex Button UI List\" option not doing anything":
            "- 教程窗口现在改为播放视频而非静态图片\r\n- 在序章断桥处添加了跳跃提示\r\n- 新增关于可破坏补给箱的教程\r\n- 净化后新增 1 秒无敌缓冲期\r\n- 冲刺现在会保留部分（25%）水平动量（实验性）\r\n- 修复了斜坡上的冲刺问题\r\n- 修复了净化后出拳无响应的问题\r\n- 将默认帧率上限设为 60\r\n- 移除了“极高”血腥选项\r\n- 移除了按键冲突确认弹窗\r\n- 修复了伽马、亮度和对比度设置\r\n- 修复了净化后视角切换失效的问题\r\n- 修复了医疗包被错误标注为现金的问题\r\n- 修复了与没有对话资源的 NPC 互动的问题\r\n- 修复了对话期间开关菜单后鼠标光标消失的问题\r\n- 新增关闭命中提示的选项\r\n- 新增关闭教程弹窗的选项\r\n- 潜在修复了金钱计数器变成负数的问题\r\n- 翻越墙体变得更容易\r\n- 新增弹药图标\r\n- 新增部分拾取音效\r\n- 新增困难模式（实验性）\r\n- 榴弹发射器价格调整为 $500\r\n- 增强了突击步枪伤害\r\n- 现在会根据所选难度增减获得的代币数量\r\n- 默认禁用鼠标平滑，并在设置菜单中新增开启选项\r\n- 修复了“性爱按键 UI 列表”选项无效的问题"
    },
    "Blueprints/UI/Menu/BPW_EndScreen": {
        "Thanks for playing!": "感谢游玩！",
        "Music": "音乐",
        "Created By": "制作人",
        "Cast": "配音阵容",
        "Credits": "制作人员",
        "NSFW SFX": "成人音效",
        "Generic Female Hunter": "普通女猎人",
        "Ghost": "幽灵",
        "Zombie": "丧尸",
        "Executioner": "处刑者",
        "Necromancer": "死灵法师",
        "Vampire Queen": "吸血鬼女王",
        "Shadow Queen": "暗影女王",
        "Warrior": "战士",
        "Richard Vermont": "理查德·佛蒙特",
        "Rebecca Kelly": "丽贝卡·凯利",
        "Rupert Evergreen": "鲁珀特·埃弗格林",
        "Bandit": "匪徒",
        "Cissy": "茜茜",
        "Mumbling Molly": "喃喃莫莉",
        "Thank you for playing! This marks the end of the story content currently available in the Alpha. You can close this screen and continue playing the game, though there won't be any further story progression.\r\n\r\nLust & Lead is a one-man effort, aside from voice talent and music, and any form of support is greatly appreciated, whether that's financial support, constructive feedback or simply words of encouragement. If you'd like to discuss the game or share your experience, feel free to join my Discord server. Links to that and my other socials can be found below.\r\n\r\nIf you've enjoyed your time with Lust & Lead and look forward to seeing more, please consider wishlisting the game on Steam! It goes a long way towards helping the game gain visibility.\r\n\r\nThat's all for now. Once again, thank you very much for playing. Richard's strange and twisted adventure will continue...":
            "感谢游玩！当前 Alpha 版的剧情内容到此告一段落。你可以关闭此界面继续游玩，不过后续暂无更多剧情推进。\r\n\r\n除了配音和音乐外，《Lust & Lead》完全由我一人独立开发。无论是资金赞助、建设性反馈，还是简单的鼓励话语，任何形式的支持我都感激不尽。如果你想讨论游戏或分享游玩体验，欢迎加入我的 Discord 服务器，下方可找到服务器及其他社交平台链接。\r\n\r\n如果你喜欢《Lust & Lead》并期待后续内容，请考虑在 Steam 上将其加入愿望单！这能极大提升游戏的曝光度。\r\n\r\n暂时就到这里。再次衷心感谢你的游玩。理查德那段诡谲扭曲的冒险还将继续……"
    },
    "Blueprints/UI/Menu/BPW_CreditsList": {
        "Music": "音乐",
        "Created By": "制作人",
        "Cast": "配音阵容",
        "NSFW SFX": "成人音效",
        "Generic Female Hunter": "普通女猎人",
        "Ghost": "幽灵",
        "Zombie": "丧尸",
        "Executioner": "处刑者",
        "Necromancer": "死灵法师",
        "Vampire Queen": "吸血鬼女王",
        "Shadow Queen": "暗影女王",
        "Warrior": "战士",
        "Richard Vermont": "理查德·佛蒙特",
        "Rebecca Kelly": "丽贝卡·凯利",
        "Rupert Evergreen": "鲁珀特·埃弗格林",
        "Bandit": "匪徒",
        "Cissy": "茜茜",
        "Mumbling Molly": "喃喃莫莉",
    },

    # Objects
    "Blueprints/Objects/BP_BigSwitch": {"Switch": "开关"},
    "Blueprints/Objects/BP_DashTutorialPickup": {"Dash Artifact": "冲刺神器"},
    "Blueprints/Objects/BP_Generator": {"Generator": "发电机"},
    "Blueprints/Objects/BP_ItemCash": {"Cash": "现金"},
    "Blueprints/Objects/BP_ItemHealthkit": {"Health Pack": "医疗包"},
    "Blueprints/Objects/BP_ItemKey": {"Key": "钥匙"},
    "Blueprints/Objects/BP_OpenableDoor": {"Door": "门"},

    # Maps/Levels/IntroMap
    "Maps/Levels/IntroMap": {
        "Cabin Key": "木屋钥匙",
        "Gasoline": "汽油",
        "Crouch": "蹲伏",
        "Jump": "跳跃",
        "Dash": "冲刺",
        "Attack": "攻击",
    },
    "Data/Maps/DA_00_IntroMap": {
        "Introduction": "序章",
        "Richard awakens to find himself in an unfamiliar location and looking particularly... unwell. He must find his way out of the Rocky Hollow.":
            "理查德醒来时发现自己身处陌生的荒野，而且模样看起来相当……不妙。他必须设法走出这片乱石幽谷。",
    },
    "Data/Maps/DA_01_Graveyard": {
        "Graveyard": "墓园",
        "[WIP] Bellemort Graveyard. It's a graveyard.": "[开发中] 贝尔莫特墓园。就是一片墓地。",
    },

    # Tutorials
    "Data/Tutorials/TDA_Artifacts": {
        "Open Loadout": "打开装备配置",
        "Artifacts": "神器",
        "Artifacts are strange and powerful objects found throughout Bellemort, granting their wielders all manner of useful abilities without much of a catch.\r\n\r\nThe trouble is, you can only carry so many of them at once. Pay attention to what each artifact offers and pick whichever ones suit your particular kind of rodeo.\r\n\r\nArtifacts with the same effects can also be stacked. If you fancy reloading six bullets faster than you can blink, a few artifacts that improve your reload speed might just be the ticket.\r\n\r\nHunters returning from Bellemort's Red Zone will often have new artifacts to sell. You might stumble across an artifact yourself, but don't count on it. Your best bet is to spend those hard-earned Chits.":
            "神器是散落在贝尔莫特各处的诡异强大物件，能赋予持有者各种实用能力，而且几乎没有副作用。\r\n\r\n唯一的麻烦是，你同时携带的数量有限。请留意每件神器的效果，挑选最适合你战斗风格的组合。\r\n\r\n相同效果的神器也可以叠加。如果你喜欢在眨眼间装满六发子弹，多带几件提升装弹速度的神器准没错。\r\n\r\n从贝尔莫特红区归来的猎人经常会出售新神器。你偶尔也可能在野外撞见一件，但别太指望运气——最稳妥的办法还是花掉那些辛苦赚来的代币。",
    },
    "Data/Tutorials/TDA_ChitsBounty": {
        "Newfield Chits and Bounty": "纽菲尔德代币与赏金",
        "Every enemy you put down during an expedition earns you some Bounty. You can spend it on weapons and supplies from Rebby's cache of Newfield equipment. Bounty doesn't carry over between expeditions, though, so there's little sense in saving it for another day.\r\n\r\nAt the end of each mission, successful or otherwise, you'll receive Newfield Chits, represented by the hexagonal coin on your HUD. Your earnings are determined by your overall score, so getting yourself killed out in the field will leave you with lighter pockets.\r\n\r\nHunters in Bellemort are looking to stockpile Chits so they can eventually exchange them for real money. As such, many will happily part with their gear, mainly artifacts, in exchange for some of that corporate currency.":
            "在远征期间每放倒一个敌人，你都能获得一些赏金。你可以用赏金在丽贝的纽菲尔德军备箱里购买武器和补给。不过赏金不会保留到下一次远征，所以没必要省着不用。\r\n\r\n每次任务结束时——无论成败——你都会获得“纽菲尔德代币”，即界面上的六边形硬币。收益取决于你的综合评分，所以如果在战场上挂掉，口袋可就要瘪不少了。\r\n\r\n贝尔莫特的猎人们都在囤积代币，好等日后兑换成真钱。因此，只要出得起这种公司货币，很多人都会乐意割爱转让自己的装备——尤其是神器。",
    },
    "Data/Tutorials/TDA_Crates": {
        "Crates": "补给箱",
        'Throughout Bellemort, you\'ll come across wooden crates bearing the letters "NF" marking them as Newfield Supply Crates. Break them open and whatever goodies tucked away inside will spill out onto the ground.\r\n\r\nAt the beginning of each wave, supply crates will appear in random locations around the arena. Their contents are a matter of luck, ranging from money to ammunition and even weapons.\r\n\r\nIt pays to keep an eye out for these crates. You never know when a little extra ammunition or a free firearm might save your hide.':
            '在贝尔莫特各地，你会看到印着“NF”字样的木箱，它们是纽菲尔德补给箱。打碎箱子，里面的好东西就会掉在地上。\r\n\r\n每波敌人开始时，补给箱会随机出现在场地各处。里面装什么全凭运气，从现金、弹药到整把武器都有可能。\r\n\r\n多留意这些箱子绝对物有所值——你永远不知道什么时候多出来的一点弹药或一把白嫖的枪就能救你一命。',
    },
    "Data/Tutorials/TDA_Dashing": {
        "Dash": "冲刺",
        "Dashing": "冲刺",
        "Sometimes, the best way to get out of trouble is to get out of the way. Dashing lets you cover short distances in a flash, allowing you to weave between enemies, evade attacks, and reach places you otherwise couldn't.\r\n\r\nA well-timed dash can also save you from certain grab attacks, granting you a brief window of invulnerability.\r\n\r\nDashing cancels your existing momentum, too. With a little practice, you can use this to break a nasty fall or make your way across particularly wide gaps.":
            "有时候，摆脱麻烦最好的办法就是赶紧闪开。冲刺能让你瞬间掠过短距离，在敌群中穿梭、躲避攻击，或是抵达原本去不了的地方。\r\n\r\n时机精准的冲刺还能提供短暂的无敌帧，帮你躲开某些抓取攻击。\r\n\r\n冲刺还会抵消你当前的动量。稍加练习，你就能用它来缓冲致命坠落，或者跨越特别宽的沟壑。",
    },
    "Data/Tutorials/TDA_Purification": {
        "Interact with Staggered Enemy": "与失衡的敌人互动",
        "Next Sex Stage": "下一性爱阶段",
        "Previous Sex Stage": "上一性爱阶段",
        "Sex and Purification": "性爱与净化",
        "Alongside regular damage, your attacks also deplete an enemy's stamina. Once their stamina is exhausted, they'll stagger, leaving them open to purification.\r\n\r\nInteracting with a staggered enemy initiates sexual purification. Progress through its stages to reach the climax and release your seed into the enemy to purify them.\r\n\r\nPurifying an enemy restores a portion of your health, alongside any additional benefits granted by your equipped artifacts.\r\n\r\nMelee attacks are especially useful for getting enemies into their staggered state. Just be warned, getting yourself killed out in the field will put you at their mercy.":
            "除了常规伤害外，你的攻击还会削减敌人的体力。一旦体力耗尽，敌人就会进入失衡状态，此时便能对其执行净化。\r\n\r\n与失衡的敌人互动即可开始性爱净化。推进各个阶段直至高潮，将你的精液注入敌人体内即可完成净化。\r\n\r\n净化敌人会恢复你的一部分生命值，同时触发你所装备神器的额外效果。\r\n\r\n近战攻击尤其擅长将敌人打入失衡状态。不过要小心，要是在战场上被打倒，任人摆布的可就是你了。",
    },
    "Data/Tutorials/TDA_RebbyShop": {
        "Interact with Rebby to open the shop": "与丽贝互动打开商店",
        "Rebby's Shop": "丽贝的商店",
        "Rebby possesses a peculiar artifact that allows her to remain hidden from enemies. Unfortunately for the poor girl, the artifact only works on women. As such, she's the one stuck lugging around a cache of weapons and supplies while you're busy fighting.\r\n\r\nYou can spend your Bounty on weapons, items, and artifact fragments. These fragments offer the same benefits as regular artifacts but only last for the duration of your current expedition. They're cheap, powerful, and well worth considering.\r\n\r\nAny weapons you no longer need can also be sold back to Rebby for a partial refund. Rebby's always happy to see a friendly face. Just try not to ogle her chest, stand on her head, or point your weapon at her. It's rude.":
            "丽贝拥有一件奇特的神器，能让她不被敌人发现。可惜对这姑娘来说，这神器只对女性有效，结果就成了她背着一大箱武器和补给在旁边待命，而你负责上前线拼命。\r\n\r\n你可以用赏金购买武器、道具和神器碎片。这些碎片的效果与正式神器相同，但仅在当前远征期间有效。它们价格便宜、威力不俗，非常值得考虑。\r\n\r\n用不上的武器也可以卖回给丽贝换回部分赏金。丽贝总是很乐意看到熟面孔——只要别老盯着她的胸看、踩她头上，或者拿枪指着她就行。那样很没礼貌。",
    },
    "Data/Tutorials/TDA_Saloon": {
        "Speak with Characters": "与角色交谈",
        "Saloon": "酒馆",
        "Cissy's Saloon is the place to be in Bellemort. Folks come here to rest their weary bones before venturing back into danger or returning to the comforts of civilization.\r\n\r\nHere, you can trade with fellow hunters, hear a tale or two, and get to know your new comrades... some a little more intimately than others.\r\n\r\nOf course, looking like an overgrown piece of broccoli isn't doing you any favors. Some folks might not give you the time of day until you've proven there's more to you than being a lean, green sex machine... Well, we're not quite there yet.\r\n\r\nIf you're after rumors, have a word with Cissy at the bar. New weapons and equipment, Rebby's your gal. If you're after something a little more experimental and spooky, speak to Molly, the hooded girl in the corner. And whenever you're ready to head back into the field, simply talk to Rupert.":
            "茜茜的酒馆是贝尔莫特最热闹的去处。大家在重返险境或回到文明世界之前，都会来这里歇歇疲惫的身子骨。\r\n\r\n在这里，你可以和其他猎人交易、听听轶闻趣事，还能和你的新同伴们加深了解……其中几位的关系或许会比别人更亲密一些。\r\n\r\n当然，长得像一根长歪了的大西兰花可不太讨喜。在你能证明自己不止是一台精瘦绿色的性爱机器之前，有些人可能连正眼都不瞧你一下……好吧，现在还没到那一步。\r\n\r\n想打听消息，去吧台找茜茜聊聊；想要新武器和装备，丽贝是你的首选；想搞点带点实验性又邪门的东西，去找角落里戴兜帽的莫莉；等准备好重返战场时，直接跟鲁珀特说话就行。",
    },
    "Data/Tutorials/TDA_Special": {
        "Use Special Artifact": "使用特殊神器",
        "Special Artifacts": "特殊神器",
        "While ordinary artifacts enhance your existing abilities, Special Artifacts grant you entirely new ones. The catch? You can only equip one at a time.\r\n\r\nSpecial Artifacts need to build up a charge before they can be activated. What charges them? Well, that's for you to figure out. Most will recharge over time, while others might require you to perform certain feats.\r\n\r\nYour equipped Special Artifact will appear in the upper-left corner of your HUD, doubling as a charge meter. Try not to let that meter run down into the red, as doing so will slow down the artifact's recharge rate":
            "普通神器只会强化你原有的能力，而特殊神器则会赋予你全新的技能。代价呢？你一次只能装备一件。\r\n\r\n特殊神器需要先积攒充能才能激活。具体怎么充能？那就得靠你自己摸索了。大多数会随时间自动恢复，但也有些需要你完成特定壮举。\r\n\r\n你装备的特殊神器会显示在界面左上角，同时兼作充能条。尽量别让充能条掉进红色区域，否则会拖慢神器的充能速度。",
    },
    "Data/Tutorials/TDA_Waves": {
        "Waves": "波次战斗",
        "As soon as you arrive in an arena, the first wave will begin. With each passing wave, you'll find yourself up against greater numbers and tougher foes.\r\n\r\nThe remaining enemy count is displayed in the upper-right corner of your HUD. Once you've put down the last of them, the shopping phase will begin, giving you a chance to stock up on weapons and supplies from Rebby. Survive every wave and you'll find yourself face-to-face with the boss of the area.\r\n\r\nWhether you come out victorious or end up six feet under, you'll be presented with a summary of your performance. Successfully completing a mission can also earn you medals and titles. While those accolades are nice to have, they won't do anything for your pockets. The number of Chits you earn is determined solely by your final score, which is calculated from your overall performance throughout the mission.":
            "一旦抵达战场，第一波敌人就会立刻开始进攻。随着波次推进，你将面对数量更多、更难缠的对手。\r\n\r\n剩余敌人数量会显示在界面右上角。放倒最后一个敌人后，就会进入购买阶段，让你有机会从丽贝那里补充武器和补给。挺过所有波次后，你将直面该区域的 Boss。\r\n\r\n无论最终凯旋还是埋骨荒野，结束后都会呈现你的表现总结。成功完成任务还能赢得勋章和称号——虽然这些荣誉看着挺风光，但可不能当钱花。你赚到的代币数量完全取决于最终评分，而评分则由你在整场任务中的综合表现决定。",
    },
    "Data/Tutorials/TDA_Weapons": {
        "Aim": "瞄准",
        "Fire": "开火",
        "Weapon Wheel": "武器轮盘",
        "Weapons": "武器",
        "A gun is your tool of trade. Whether you're dealing with a foe you can't get close to or simply one you'd rather keep at a distance, a trusty firearm is your best friend.\r\n\r\nShooting from the hip works just fine in a pinch, but aiming down your sights improves accuracy and gives you better control of your bullet spread. Just remember that aiming slows you down, making you an easier target.\r\n\r\nThe weapon wheel allows you to select from your arsenal. Hold the associated input to bring up the wheel, or tap it to swap between your two most recently selected weapons. Alternatively, you can cycle through your weapons one at a time.\r\n\r\nNow, look up and try shooting out those wooden boards holding up the gasoline.":
            "枪械是你吃饭的家伙。无论是对付无法近身的敌人，还是单纯想保持安全距离，一把可靠的枪都是你最好的伙伴。\r\n\r\n紧急情况下腰射凑合能用，但举枪瞄准能提高精度并更好地控制弹道散布。不过别忘了，瞄准会降低你的移动速度，让你更容易成为活靶子。\r\n\r\n武器轮盘可以让你从军械库中挑选武器。按住对应按键即可呼出轮盘，轻按则可在最近使用的两把武器间快速切换；你也可以逐一把武器切着看。\r\n\r\n现在抬头看看，试着打掉架着汽油桶的那几块木板。",
    },

    # Weapons & Ammo
    "Data/Weapons/Ammo/DA_Ammo_45ACP": {".45 Cal": ".45 口径弹药"},
    "Data/Weapons/Ammo/DA_Ammo_Buckshot": {"Shotgun Shells": "霰弹"},
    "Data/Weapons/Ammo/DA_Ammo_Rifle": {"Rifle Ammo": "步枪弹药"},
    "Data/Weapons/Ammo/DA_GrenadeRounds": {"Grenade Rounds": "榴弹"},
    "Data/Weapons/DA_AssaultRifle": {"Assault Rifle": "突击步枪"},
    "Data/Weapons/DA_Brastil": {"Lost Pistol": "失落手枪"},
    "Data/Weapons/DA_GrenadeLauncher": {"Grenade Launcher": "榴弹发射器"},
    "Data/Weapons/DA_HuntingRifle": {"Hunting Rifle": "猎枪"},
    "Data/Weapons/DA_Pistol": {"Pistol": "手枪"},
    "Data/Weapons/DA_Revolver": {"Revolver": "左轮手枪"},
    "Data/Weapons/DA_Shotgun": {"Shotgun": "霰弹枪"},
    "Data/Weapons/DA_SniperRifle": {"Sniper Rifle": "狙击步枪"},

    # ShopItems
    "Data/ShopItems/Artifacts/DA_Artifact_BulletTime": {
        "Bullet Time": "子弹时间",
        "Allows the user to slow down time.": "让使用者能够减缓时间流逝。",
    },
    "Data/ShopItems/Artifacts/DA_Artifact_ExtraDash": {
        "Extra Dash": "额外冲刺",
        "Grants the user an additional dash movement ability.": "赋予使用者一次额外的冲刺能力。",
    },
    "Data/ShopItems/Artifacts/DA_Artifact_ExtraJump": {
        "Extra Jump": "额外跳跃",
        "Grants the user an additional jump.": "赋予使用者一次额外的空中跳跃。",
    },
    "Data/ShopItems/Artifacts/DA_Artifact_FallDamage": {
        "Fall Damage Reduction": "坠落减伤",
        "Reduces fall damage by 50%.": "使坠落伤害降低 50%。",
    },
    "Data/ShopItems/Artifacts/DA_Artifact_ReloadSpeed": {
        "Faster Reload": "快速装弹",
        "Reloads are now 50% faster.": "装弹速度提升 50%。",
    },
    "Data/ShopItems/Buffs/DA_Buff_FasterReload": {
        "Faster Reload": "快速装弹",
        "Reload speed increased by 25%.": "装弹速度提高 25%。",
    },
    "Data/ShopItems/Buffs/DA_Buff_MoreHealth10": {
        "More Health": "生命提升",
        "Add 10% to your max health.": "最大生命值提升 10%。",
    },
    "Data/ShopItems/Curses/DA_CurseReducedHealth": {
        "Reduced Health": "生命削减",
        "Lose 25% of your max health.": "最大生命值降低 25%。",
    },
    "Data/ShopItems/Curses/DA_CurseReducedHealth50": {
        "Reduced Health": "生命削减",
        "Lose 50% of your max health.": "最大生命值降低 50%。",
    },
    "Data/ShopItems/DA_HealthPack": {
        "Health Pack": "医疗包",
        "Heals 50 units of health.": "恢复 50 点生命值。",
    },
    "Data/ShopItems/DA_Resupply": {
        "Ammo Resupply": "弹药补给",
        "Partially resupplies ammo for all current weapons.": "为当前所有武器补充部分弹药。",
    },

    # Enemies
    "Data/Enemies/DA_Boss_VampireQueen": {"Vampire Queen": "吸血鬼女王"},
    "Data/Enemies/DA_Enemy_Executioner": {"Executioner": "处刑者"},
    "Data/Enemies/DA_Enemy_Necromancer": {"Necromancer": "死灵法师"},
    "Data/Enemies/DA_Enemy_Shambler": {"Shambler": "蹒跚者"},
    "Data/Enemies/DA_Enemy_Warrior": {"Warrior": "战士"},

    # Interactions
    "Data/Interactions/DA_ArmPinBehind": {
        "Arm Pin From Behind": "背后反剪双臂",
        "Grab her arm and pin it against her back": "抓住她的手臂反剪到背后",
    },
    "Data/Interactions/DA_Blowjob_Humanoid": {
        "Blowjob": "口交",
        "Grab her by the head and force her to her knees": "按住她的脑袋迫使她跪下",
    },
    "Data/Interactions/DA_Doggy_LargeHumanoid": {
        "Doggy": "后入式",
        "Push her down and grab her legs": "把她推倒并抓住她的双腿",
    },
    "Data/Interactions/DA_Missionary_LargeHumanoid": {
        "Pile Driver": "打桩机式",
        "Push her down and grab her legs": "把她推倒并抓住她的双腿",
    },
    "Data/Interactions/DA_PileDriver_Humanoid": {
        "Pile Driver": "打桩机式",
        "Push her down and grab her legs": "把她推倒并抓住她的双腿",
    },
    "Data/Interactions/DA_StandingMissionary_Humanoid": {
        "Standing Missionary": "站立传教士式",
        "Grab her by the waist and carry her": "揽住她的腰把她抱起来",
    },
    "Data/Interactions/DA_VampireQueenBossSequence": {
        "Vampire Queen Defeat": "征服吸血鬼女王",
        "Full defeat sequence of the Vampire Queen": "吸血鬼女王的完整战败演出",
    },
    "Data/Interactions/DA_WallSexBack_Humanoid": {
        "Wall Sex Back": "按墙后入",
        "Shove her against a wall and hold her in place": "把她按在墙上固定住",
    },
    "Data/Interactions/DA_WallSexFront_Humanoid": {
        "Wall Sex Front": "按墙正面",
        "Shove her against a wall and hold her in place": "把她按在墙上固定住",
    },
    "Data/Interactions/DA_ZFemdom_Humanoid": {
        "Defeat Riding": "战败女上位",
        "She rides you after defeating you": "她击败你后骑乘在你身上",
    },
    "Data/Interactions/DA_ZFemdom_Humanoid1": {
        "Defeat Riding": "战败女上位",
        "She rides you after defeating you": "她击败你后骑乘在你身上",
    },

    # AI Names
    "Blueprints/AI/BP_BaseEnemy": {"a Shambler": "一只蹒跚者"},
    "Blueprints/AI/BP_BaseFriendly": {"Friendly": "友方"},
    "Blueprints/AI/BP_Cissy": {"Cissy": "茜茜"},
    "Blueprints/AI/BP_ExecutionerEnemy": {"an Executioner": "一名处刑者"},
    "Blueprints/AI/BP_HunterMale": {"Hunter": "猎人"},
    "Blueprints/AI/BP_Molly": {"Mumbling Molly": "喃喃莫莉"},
    "Blueprints/AI/BP_Necromancer": {"a Necromancer": "一名死灵法师"},
    "Blueprints/AI/BP_Rebby": {"Rebby": "丽贝"},
    "Blueprints/AI/BP_RichardChar": {"Rupert": "鲁珀特"},
    "Blueprints/AI/BP_Rupert": {"Rupert": "鲁珀特"},
    "Blueprints/AI/BP_WarriorEnemy": {"a Warrior": "一名战士"},
    "Blueprints/AI/Boss/BP_BaseBoss": {"the Vampire Queen": "吸血鬼女王"},

    # Player Stats & Inputs
    "Blueprints/Player/DA_PlayerStats": {
        "Times Jumped": "跳跃次数",
        "The amount of times you've jumped.": "你跳跃的总次数。",
        "Times Dashed": "冲刺次数",
        "The amount of times you've dashed.": "你冲刺的总次数。",
        "Objects Climbed": "翻越次数",
        "The amount of times you've mantled up on a surface.": "你翻越障碍物表面的总次数。",
        "Distance Travelled": "移动距离",
        "Shots Fired": "开火次数",
        "The amount of bullets fired from a gun.": "使用枪械发射的子弹总数。",
        "Money Earned": "累计收入",
        "Overall amount of money earned.": "累计获得的总金额。",
        "Damage Taken": "承受伤害",
        "Overall damage taken.": "累计承受的总伤害。",
        "Time Spent Having Sex": "性爱时长",
        "How long you've spent in sex sequences.": "你在性爱场景中度过的总时间。",
        "Air Time": "滞空时间",
        "Amount of time spent falling.": "处于下落或滞空状态的总时间。",
        "Dealt Damage": "造成伤害",
        "Damage dealt to enemies.": "对敌人造成的总伤害。",
        "Kill Count": "击杀数",
        "Enemies killed.": "击杀的敌人数量。",
        "Accuracy": "命中率",
        "Your overall accuracy.": "你的整体射击命中率。",
        "Purifications": "净化次数",
        "Times you've purified an enemy.": "你净化敌人的总次数。",
    },
    "Blueprints/Player/Inputs/IA_Attack": {"Attack": "攻击"},
    "Blueprints/Player/Inputs/IA_DropWeapon": {"Attack": "攻击"},
    "Blueprints/Player/Inputs/IMC_CinematicPlayer": {"Interact": "互动"},
    "Blueprints/Player/Inputs/IMC_PlayerCharacter": {
        "Attack": "攻击",
        "Reload": "装弹",
        "Dash": "冲刺",
        "Aim": "瞄准",
        "Crouch": "蹲伏",
        "Melee": "近战",
        "Interact": "互动",
        "Scope In": "开镜放大",
        "Scope Out": "关镜缩小",
        "DropWeapon": "丢弃武器",
        "SpecialMove": "特殊行动",
        "MidGameMenu": "暂停菜单",
        "Jump": "跳跃",
    },
    "Blueprints/Player/Inputs/Interactions/IMC_InteractiveScene": {
        "Toggle Scene Perspective": "切换场景视角",
        "Previous Scene Stage": "上一场景阶段",
        "Next Scene Stage": "下一场景阶段",
        "Activate Scene Action": "触发场景动作",
    },

    # Weapons BP
    "Blueprints/Weapons/BP_BaseWeaponPickup": {"Pick up": "拾取"},
    "Blueprints/Weapons/PDA_WeaponDefinition": {"This is a gun.": "这是一把枪。"},

    # Chapter 1 Dialogues
    "Data/Dialogue/DS_DeadBodyTutorial": {
        "Well, that can't be good.": "嗯，这看着可不妙。",
    },
    "Data/Dialogue/DS_Rupert": {
        "Ah, Richie. Ready for off?": "啊，里奇。准备好出发了吗？",
        "Bye": "再见",
        "Be seeing you.": "回头见。",
        "Let's go.": "走吧。",
    },
}

# Extra UI descriptions (unkeyed)
EXTRA_UI_TRANS = {
    "Overall volume level for all audio.": "所有音频的整体音量大小。",
    "Volume level for background music.": "背景音乐的音量大小。",
    "Volume level for in-game sound effects.": "游戏内音效的音量大小。",
    "Show subtitles during in-game dialogue and cutscenes.": "在游戏内对话和过场动画期间显示字幕。",
    "Volume level for male voices.": "男性角色语音的音量大小。",
    "Volume level for female voices.": "女性角色语音的音量大小。",
    "Size of displayed subtitles.": "显示字幕的字体大小。",
    "How much Richard speaks during gameplay.": "理查德在游玩过程中说话的频率。",
    "Volume level for voices.": "角色语音的音量大小。",
    "Volume level for menu and general UI sounds.": "菜单与通用界面的音效音量。",
    "Choose which button icon style to display for controller prompts.": "选择手柄提示所显示的按键图标样式。",
    "Toggles between holding down to crouch instead of tapping.": "切换为按住蹲伏或轻按切换蹲伏。",
    "Toggles between holding down to aim instead of tapping.": "切换为按住瞄准或轻按切换瞄准。",
    "Enables hitmarkers that show when dealing damage to enemies and objects.": "启用对敌人和物体造成伤害时的命中准星提示。",
    "Show cosmetic customization during cutscenes or use vanilla appearances.": "在过场动画中显示自定义外观，或使用默认外观。",
    "Inverts Y-Axis camera controls.": "反转镜头上下（Y轴）控制。",
    "The amount of time it takes before corpses despawn. Can affect both performance and gameplay.": "尸体消失前的保留时间。可能会同时影响性能与游戏体验。",
    "Displays a more anatomically correct beating heart. Not for the squeamish.": "显示更符合解剖学构造的跳动心脏。胆小者慎开。",
    "Show blood when shooting enemies.": "射击敌人时显示血液效果。",
    "How much blood and gore should occur during gameplay (doesn't affect corpses or enemy designs).": "游玩过程中出现的血液与血腥效果程度（不影响尸体或敌人模型设计）。",
    "Adds spotlights to sex scenes.": "为性爱场景添加聚光灯照明。",
    "Show the keybinds for sex scenes.": "显示性爱场景的操作按键提示。",
    "Enables tutorial modals. Button prompts still display.": "启用教程弹窗。按键提示仍会正常显示。",
    "Smooths mouse movement for more fluid camera motion, at the expense of input responsiveness.": "平滑鼠标移动以获得更流畅的镜头运动，但会略微降低输入响应速度。",
    "Quality of post-processing effects like bloom and depth of field.": "泛光、景深等后期处理效果的质量。",
    "Set the display resolution. Higher resolutions provide sharper image quality but require more GPU power.": "设置显示分辨率。更高的分辨率画面更锐利，但需要更强的显卡性能。",
    "Quality level used to smooth jagged edges on geometry.": "用于平滑几何体锯齿边缘的抗锯齿质量等级。",
    "Adjust horizontal field of view.": "调整水平视野角度。",
    "Preset that adjusts all graphics settings at once.": "一键调整所有画质设置的预设方案。",
    "Quality of indirect lighting. Higher settings improve light bounce and color bleed.": "间接光照质量。更高的设置可改善光线反弹与色彩溢色效果。",
    "Quality of screen-space reflections.": "屏幕空间反射的质量。",
    "Quality of surface shading calculations. Higher settings improve material detail.": "表面着色计算质量。更高的设置可提升材质细节。",
    "Controls how the game is displayed on your monitor. Fullscreen offers the best performance, while windowed modes allow easier multitasking.": "控制游戏在显示器上的显示方式。全屏模式性能最佳，窗口模式则方便多任务切换。",
    "Utilize Virtual Shadow Maps for the game's shadows NOTE: This is currently experimental and can tank performance. If you have performance issues, turn this off.": "使用虚拟阴影贴图渲染游戏阴影。注意：该功能目前仍处于实验阶段，可能会大幅拖累性能；如遇卡顿请将其关闭。",
    "Synchronize frame rate with monitor refresh rate to prevent screen tearing.": "将帧率与显示器刷新率同步，以防止画面撕裂。",
    "Quality of foliage rendering and density.": "植被渲染质量与密度。",
    "Anti-aliasing method to use.": "要使用的抗锯齿技术。",
    "Adjust the contrast of the display. Higher values make the image darker.": "调整画面对比度。数值越高，暗部越深沉。",
    "Adjust the brightness of the display. Higher values make the image brighter.": "调整画面亮度。数值越高，画面越明亮。",
    "Adjust the gamma of the display. Higher values make the image brighter.": "调整画面伽马值。数值越高，画面整体越亮。",
    "Render the scene at a percentage of the display resolution. Lower values improve performance.": "按显示分辨率的百分比渲染场景。降低该值可提升性能。",
    "Switch between unfiltered pixelated textures and smooth filtered textures.": "在未过滤的像素化纹理与平滑过滤纹理之间切换。",
    "Resolution of textures. Higher settings use more VRAM but look sharper.": "纹理分辨率。更高的设置会占用更多显存，但画面更清晰。",
    "Applies dithering to hair so that it smooths out. NOTE: Best used with TSR or TAA Anti-Aliasing Methods.": "对毛发应用抖动平滑处理。注意：搭配 TSR 或 TAA 抗锯齿效果最佳。",
    "Distance at which objects render at full detail.": "物体以完整细节渲染的距离。",
    "Shadow quality and resolution. Higher settings improve shadow detail.": "阴影质量与分辨率。更高的设置可提升阴影细节。",
    "Quality of visual effects like particles and decals.": "粒子与贴花等视觉特效的质量。",
    "Intensity of the bloom effect. Creates a glow around bright areas.": "泛光效果的强度，在明亮区域周围产生光晕。",
    "Limit the maximum frame rate. Lower values reduce GPU usage.": "限制最大帧率。较低的数值可降低显卡占用。",
    "Select a binding and press the desired input to remap this action.": "选择一个键位并按下目标按键以重新绑定此操作。",
}

batch1_prefixes = (
    "Blueprints/UI/",
    "Blueprints/Objects/",
    "Blueprints/Player/",
    "Blueprints/Weapons/",
    "Blueprints/AI/",
    "Data/Tutorials/",
    "Data/Weapons/",
    "Data/ShopItems/",
    "Data/Enemies/",
    "Data/Interactions/",
    "Data/Maps/",
    "Maps/Levels/IntroMap",
)

plan = {}

for fpath, items in ft.items():
    is_batch1 = fpath.startswith(batch1_prefixes) or fpath in ("Data/Dialogue/DS_DeadBodyTutorial", "Data/Dialogue/DS_Rupert")
    if not is_batch1:
        continue
    file_map = PER_FILE.get(fpath, {})
    patches = []
    for it in items:
        orig = it["text"]
        tr = file_map.get(orig) or GLOBAL_UI.get(orig)
        if tr and tr != orig:
            patches.append({"key": it["key"], "orig": orig, "trans": tr})
    if patches:
        plan[fpath] = patches

# Add extra unkeyed UI strings
for fpath, items in extra_ui.items():
    for it in items:
        orig = it["orig"]
        tr = EXTRA_UI_TRANS.get(orig)
        if tr and tr != orig:
            plan.setdefault(fpath, []).append({"key": None, "orig": orig, "trans": tr})

out_path = os.path.join(work, "patch_plan_batch1.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(plan, f, ensure_ascii=False, indent=2)

print("Batch 1 plan files:", len(plan), "total patches:", sum(len(v) for v in plan.values()))
