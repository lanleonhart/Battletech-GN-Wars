// Run in a separate process. Exclude this test file from the mod build.
using System;
using System.IO;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Text;
using GnWars;
using Localize;
using Culture = Localize.Strings.Culture;

internal static class ContentTests
{
    private sealed class Provider : BattleTech.CSVStringsProvider
    {
        public void Select(Culture c) { culture = c; }
    }

    private static void Equal(string expected, string actual)
    {
        if (expected != actual)
            throw new Exception("Expected [" + expected + "], got [" + actual + "]");
    }

    public static void Main(string[] args)
    {
        string managed = Path.GetFullPath(args[0]);
        AppDomain.CurrentDomain.AssemblyResolve += delegate(object sender, ResolveEventArgs ev)
        {
            string name = new AssemblyName(ev.Name).Name;
            if (Path.GetFileName(name) != name) return null;
            string dll = Path.Combine(managed, name + ".dll");
            return File.Exists(dll) ? Assembly.LoadFrom(dll) : null;
        };
        Run(args[1]);
    }

    [MethodImpl(MethodImplOptions.NoInlining)]
    private static void Run(string file)
    {
        const string mod = "CustomFilters";
        const string allWeapons = "tabs[0].Buttons[0].Text";
        const string allAmmo = "tabs[1].Buttons[0].Text";
        Equal("All", RussianContent.Label(mod, allWeapons, "All"));
        var provider = new Provider();
        provider.Select(Culture.CULTURE_EN_US);
        Strings.Initialize(provider, null);

        int count = 0;
        var rows = File.ReadAllLines(file);
        if (rows.Length == 0) throw new Exception("No test data");
        foreach (Culture c in Enum.GetValues(typeof(Culture)))
        {
            provider.Select(c);
            foreach (string row in rows)
            {
                string[] cells = Array.ConvertAll(row.Split('\t'),
                    x => Encoding.UTF8.GetString(Convert.FromBase64String(x)));
                if (cells.Length != 4) throw new Exception("Malformed test data");
                Equal(c == Culture.CULTURE_RU_RU ? cells[3] : cells[2],
                    RussianContent.Label(cells[0], cells[1], cells[2]));
                ++count;
            }
        }
        provider.Select(Culture.CULTURE_RU_RU);
        Equal("Всё", RussianContent.Label(mod, allWeapons, "All"));
        Equal("Все", RussianContent.Label(mod, allAmmo, "All"));
        Equal("Обычный", RussianContent.Label("GN Difficulty Settings", "diff_gn_provuse/diff_gn_provuse_100", "Normal"));
        Equal("Обычная", RussianContent.Label("GN Difficulty Settings", "diff_gn_healing/diff_gn_healing_100", "Normal"));
        Equal("All", RussianContent.Label(null, allWeapons, "All"));
        Equal("All", RussianContent.Label(mod, null, "All"));
        Equal("All", RussianContent.Label("Customfilters", allWeapons, "All"));
        Equal("All", RussianContent.Label(mod, allWeapons + " ", "All"));
        Equal("All {0}", RussianContent.Label(mod, allWeapons, "All {0}"));
        Equal("All ", RussianContent.Label(mod, allWeapons, "All "));
        Equal(null, RussianContent.Label(mod, allWeapons, null));
        provider.Select(Culture.CULTURE_EN_US);
        Equal("All", RussianContent.Label(mod, allAmmo, "All"));
        Console.WriteLine("Passed {0} checks across all game cultures for {1} entries, plus context and fallback cases.", count, rows.Length);
    }
}
