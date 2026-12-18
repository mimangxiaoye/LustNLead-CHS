using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using UAssetAPI;
using UAssetAPI.UnrealTypes;
using UAssetAPI.ExportTypes;
using Newtonsoft.Json;

class PatchItem
{
    public string? key { get; set; }
    public string orig { get; set; } = "";
    public string trans { get; set; } = "";
}

class Program
{
    static void Main(string[] args)
    {
        if (args.Length < 2)
        {
            Console.WriteLine("Usage: uasset_tool patch-batch <legacy_root> <patch_plan_json> <out_mod_root>");
            return;
        }

        string cmd = args[0];
        if (cmd == "patch")
        {
            string inFile = args[1];
            string mapFile = args[2];
            string outFile = args[3];
            var dict = JsonConvert.DeserializeObject<Dictionary<string, string>>(File.ReadAllText(mapFile, Encoding.UTF8))!;
            var items = new List<PatchItem>();
            foreach (var kv in dict)
                items.Add(new PatchItem { orig = kv.Key, trans = kv.Value });

            var asset = new UAsset(inFile, EngineVersion.VER_UE5_6);
            int totalReplaced = PatchAsset(asset, items, out _);
            if (totalReplaced > 0)
            {
                Directory.CreateDirectory(Path.GetDirectoryName(outFile)!);
                asset.Write(outFile);
            }
            Console.WriteLine($"Patched {totalReplaced} strings in {Path.GetFileName(inFile)}");
        }
        else if (cmd == "patch-batch")
        {
            string legacyRoot = args[1];
            string planFile = args[2];
            string outRoot = args[3];

            var plan = JsonConvert.DeserializeObject<Dictionary<string, List<PatchItem>>>(
                File.ReadAllText(planFile, Encoding.UTF8))!;

            int filesPatched = 0;
            int totalStrings = 0;
            int missedStrings = 0;

            foreach (var kv in plan)
            {
                string relPath = kv.Key.Replace('/', Path.DirectorySeparatorChar).Replace('\\', Path.DirectorySeparatorChar);
                if (!relPath.EndsWith(".uasset", StringComparison.OrdinalIgnoreCase) &&
                    !relPath.EndsWith(".umap", StringComparison.OrdinalIgnoreCase))
                {
                    string uassetTry = Path.Combine(legacyRoot, relPath + ".uasset");
                    string umapTry = Path.Combine(legacyRoot, relPath + ".umap");
                    if (File.Exists(uassetTry)) relPath += ".uasset";
                    else if (File.Exists(umapTry)) relPath += ".umap";
                    else relPath += ".uasset";
                }

                string inFile = Path.Combine(legacyRoot, relPath);
                if (!File.Exists(inFile))
                {
                    Console.WriteLine($"[WARN] Missing file: {inFile}");
                    continue;
                }

                var asset = new UAsset(inFile, EngineVersion.VER_UE5_6);
                int replaced = PatchAsset(asset, kv.Value, out int missed);
                if (replaced > 0)
                {
                    string outFile = Path.Combine(outRoot, relPath);
                    Directory.CreateDirectory(Path.GetDirectoryName(outFile)!);
                    asset.Write(outFile);
                    filesPatched++;
                    totalStrings += replaced;
                }
                if (missed > 0)
                {
                    missedStrings += missed;
                    Console.WriteLine($"[MISS] {kv.Key}: {missed} items not matched");
                }
            }

            Console.WriteLine($"Done. Files patched: {filesPatched}, Strings replaced: {totalStrings}, Missed items: {missedStrings}");
        }
    }

    static int PatchAsset(UAsset asset, List<PatchItem> items, out int missedCount)
    {
        var keyed = new Dictionary<string, string>(StringComparer.Ordinal);
        var unkeyed = new Dictionary<string, string>(StringComparer.Ordinal);
        var matchedKeys = new HashSet<string>(StringComparer.Ordinal);

        foreach (var it in items)
        {
            if (string.IsNullOrEmpty(it.trans) || it.trans == it.orig) continue;
            if (!string.IsNullOrEmpty(it.key))
                keyed[it.key + "\0" + it.orig] = it.trans;
            else
                unkeyed[it.orig] = it.trans;
        }

        int totalReplaced = 0;
        for (int i = 0; i < asset.Exports.Count; i++)
        {
            if (asset.Exports[i] is RawExport re && re.Data != null && re.Data.Length > 0)
            {
                var (newData, count) = PatchBytes(re.Data, keyed, unkeyed, matchedKeys);
                if (count > 0)
                {
                    re.Data = newData;
                    totalReplaced += count;
                }
            }
        }

        missedCount = 0;
        foreach (var k in keyed.Keys)
            if (!matchedKeys.Contains("K:" + k)) missedCount++;
        foreach (var k in unkeyed.Keys)
            if (!matchedKeys.Contains("U:" + k)) missedCount++;

        return totalReplaced;
    }

    static (byte[], int) PatchBytes(
        byte[] data,
        Dictionary<string, string> keyed,
        Dictionary<string, string> unkeyed,
        HashSet<string> matchedKeys)
    {
        using var ms = new MemoryStream(data.Length + 256);
        int i = 0;
        int n = data.Length;
        int count = 0;

        while (i < n)
        {
            if (i + 6 <= n)
            {
                int len = BitConverter.ToInt32(data, i);
                string? s = null;
                int byteLen = 0;

                if (len >= 2 && len <= 8192 && i + 4 + len <= n && data[i + 4 + len - 1] == 0)
                {
                    bool ok = true;
                    for (int k = 0; k < len - 1; k++)
                    {
                        byte b = data[i + 4 + k];
                        if (!(b == 9 || b == 10 || b == 13 || (b >= 32 && b <= 126)))
                        {
                            ok = false;
                            break;
                        }
                    }
                    if (ok)
                    {
                        s = Encoding.ASCII.GetString(data, i + 4, len - 1);
                        byteLen = len;
                    }
                }
                else if (len <= -2 && len >= -8192)
                {
                    int charCount = -len;
                    int uBytes = charCount * 2;
                    if (i + 4 + uBytes <= n && data[i + 4 + uBytes - 2] == 0 && data[i + 4 + uBytes - 1] == 0)
                    {
                        s = Encoding.Unicode.GetString(data, i + 4, uBytes - 2);
                        byteLen = uBytes;
                    }
                }

                if (s != null)
                {
                    string? tr = null;
                    // Check if preceded by 32-char hex key + null terminator (and 0x21 0x00 0x00 0x00 before that)
                    if (i >= 37 && data[i - 1] == 0 &&
                        data[i - 37] == 0x21 && data[i - 36] == 0 && data[i - 35] == 0 && data[i - 34] == 0)
                    {
                        string key = Encoding.ASCII.GetString(data, i - 33, 32);
                        string composite = key + "\0" + s;
                        if (keyed.TryGetValue(composite, out tr))
                        {
                            matchedKeys.Add("K:" + composite);
                        }
                    }

                    if (tr == null && unkeyed.TryGetValue(s, out tr))
                    {
                        matchedKeys.Add("U:" + s);
                    }

                    if (!string.IsNullOrEmpty(tr))
                    {
                        byte[] utf16 = Encoding.Unicode.GetBytes(tr + "\0");
                        int negLen = -(utf16.Length / 2);
                        ms.Write(BitConverter.GetBytes(negLen), 0, 4);
                        ms.Write(utf16, 0, utf16.Length);
                        i += 4 + byteLen;
                        count++;
                        continue;
                    }
                }
            }

            ms.WriteByte(data[i]);
            i++;
        }

        return (ms.ToArray(), count);
    }
}
