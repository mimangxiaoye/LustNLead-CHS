using System;
using System.IO;
using UAssetAPI;
using UAssetAPI.UnrealTypes;
using UAssetAPI.ExportTypes;

class Program
{
    static void Main(string[] args)
    {
        string cmd = args[0];
        if (cmd == "redirect-to-droid")
        {
            string inPath = args[1];
            string outPath = args[2];
            var asset = new UAsset(inPath, EngineVersion.VER_UE5_6);

            // Replace package imports & fontface imports cleanly:
            // Keep one canonical Package (/Engine/EngineFonts/Faces/DroidSansFallback)
            // and one canonical FontFace (DroidSansFallback) — remap all references in Export raw data!
            int pkgTargetIdx = -1;
            int faceTargetIdx = -1;
            var remappedFaceIndices = new System.Collections.Generic.HashSet<int>();

            for (int i = 0; i < asset.Imports.Count; i++)
            {
                var imp = asset.Imports[i];
                if (imp.ClassName.ToString() == "Package" &&
                    imp.ObjectName.ToString().StartsWith("/Game/Textures/UI/Font/"))
                {
                    if (pkgTargetIdx == -1) pkgTargetIdx = -(i + 1);
                }
                else if (imp.ClassName.ToString() == "FontFace")
                {
                    if (faceTargetIdx == -1) faceTargetIdx = -(i + 1);
                    remappedFaceIndices.Add(-(i + 1));
                }
            }

            Console.WriteLine($"  Canonical pkgTarget={pkgTargetIdx}, faceTarget={faceTargetIdx}, faces={remappedFaceIndices.Count}");

            // Set ALL FontFace imports to point to DroidSansFallback (or better: check if single-entry swap works in RawExport)
            // Even cleaner: keep unique import structure in case IoStore hashes imports by (Outer, Name)?
            // Actually, in UE5 cooked ZenLoader, imports are resolved by GlobalObjectKey (package hash + export hash).
            // So rewriting every FontFace import's Package to /Engine/EngineFonts/Faces/DroidSansFallback AND replacing raw FPackageIndex
            // references in the RawExport with faceTargetIdx avoids ANY duplicate import entry!
            if (asset.Exports[0] is RawExport re && remappedFaceIndices.Count > 1)
            {
                byte[] data = (byte[])re.Data.Clone();
                int swapped = 0;
                for (int off = 0; off <= data.Length - 4; off++)
                {
                    int val = BitConverter.ToInt32(data, off);
                    if (remappedFaceIndices.Contains(val) && val != faceTargetIdx)
                    {
                        byte[] nb = BitConverter.GetBytes(faceTargetIdx);
                        Array.Copy(nb, 0, data, off, 4);
                        swapped++;
                    }
                }
                re.Data = data;
                Console.WriteLine($"  Swapped {swapped} FPackageIndex refs in RawExport to {faceTargetIdx}");
            }

            // Now remove extra unused FontFace/Package imports? No, shifting import indices would break -1..-15.
            // Better: leave only faceTargetIdx pointing to DroidSansFallback, and leave the other unused FontFace imports
            // alone (or point ONLY faceTargetIdx and its pkgTargetIdx to DroidSansFallback).
            // Wait: if we ONLY rename faceTargetIdx and pkgTargetIdx, then the other 5 FontFaces are still imported
            // as unreferenced entries (no crash, valid original assets!), AND ALL 6 typeface slots use DroidSansFallback!
            if (pkgTargetIdx != -1)
            {
                var pImp = asset.Imports[-pkgTargetIdx - 1];
                Console.WriteLine($"  Pkg [{pkgTargetIdx}]: {pImp.ObjectName} -> /Engine/EngineFonts/Faces/DroidSansFallback");
                pImp.ObjectName = FName.FromString(asset, "/Engine/EngineFonts/Faces/DroidSansFallback");
            }
            if (faceTargetIdx != -1)
            {
                var fImp = asset.Imports[-faceTargetIdx - 1];
                Console.WriteLine($"  FontFace [{faceTargetIdx}]: {fImp.ObjectName} -> DroidSansFallback");
                fImp.ObjectName = FName.FromString(asset, "DroidSansFallback");
                fImp.OuterIndex = new FPackageIndex(pkgTargetIdx);
            }

            Directory.CreateDirectory(Path.GetDirectoryName(outPath)!);
            asset.Write(outPath);
            Console.WriteLine($"Saved {outPath}");
        }
    }
}
