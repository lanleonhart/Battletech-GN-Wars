// Test executable only. This file must never be linked into any mod or the game.
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Reflection;
using System.Runtime.CompilerServices;
using System.Text;
using GnWars;
using Localize;
using Culture = Localize.Strings.Culture;

internal static class OfflineTest
{
    static int Main(string[] args)
    {
        try
        {
            string managed = Path.GetFullPath(args[0]);
            AppDomain.CurrentDomain.AssemblyResolve += delegate(object sender, ResolveEventArgs ev)
            {
                string name = new AssemblyName(ev.Name).Name;
                if (Path.GetFileName(name) != name) return null;
                string path = Path.Combine(managed, name + ".dll");
                return File.Exists(path) ? Assembly.LoadFrom(path) : null;
            };
            Run(args[1]);
            return 0;
        }
        catch (Exception ex) { Console.Error.WriteLine(ex); return 1; }
    }

    // Keep references to game types out of Main until the resolver is ready.
    [MethodImpl(MethodImplOptions.NoInlining)]
    private static void Run(string source)
    {
        if (Strings.Initialized) throw new Exception("Test requires a fresh process.");
        Equal("War Room", RussianUi.Label("War Room"));
        var catalog = Expected(source);
        var provider = new TestProvider();
        provider.Select(Culture.CULTURE_EN_US);
        Strings.Initialize(provider, null);
        int checks = 0;
        foreach (Culture language in Enum.GetValues(typeof(Culture)))
        {
            provider.Select(language);
            if (Strings.CurrentCulture != language) throw new Exception("Game language did not change.");
            foreach (var row in catalog)
            {
                Equal(language == Culture.CULTURE_RU_RU ? row.Value : row.Key, RussianUi.Label(row.Key));
                ++checks;
            }
        }
        provider.Select(Culture.CULTURE_RU_RU);
        Equal("Штаб", RussianUi.Label("War Room"));
        Equal("Сетевая игра", RussianUi.Label("Multiplayer"));
        Equal("СЕТЕВАЯ ИГРА", RussianUi.Label("MULTIPLAYER"));
        Equal("ИГРОК", RussianUi.Label("PLAYER"));
        Equal("War Room / Factory", RussianUi.Label("War Room / Factory"));
        Equal(" War Room", RussianUi.Label(" War Room"));
        Equal("wAr RooM", RussianUi.Label("wAr RooM"));
        Equal(null, RussianUi.Label(null));
        Equal("", RussianUi.Label(""));
        Equal("Вы организатор сеанса.\n\nКод приглашения", RussianUi.Label("Hosting.\n\nInvite code:"));
        Equal("3 <color=#ffffff>из 4</color>", String.Format(CultureInfo.InvariantCulture,
            RussianUi.Label("{0} <color={1}>of {2}</color>"), 3, "#ffffff", 4));
        Equal("Штаб / Factory", RussianUi.Label("War Room") + " / " + "Factory");
        provider.Select(Culture.CULTURE_DE_DE);
        Equal("War Room", RussianUi.Label("War Room"));
        provider.Select(Culture.CULTURE_RU_RU);
        Equal("Штаб", RussianUi.Label("War Room"));
        Console.WriteLine("Passed {0} culture checks for {1} exact keys and all additional tests.", checks, catalog.Count);
    }

    private static Dictionary<string, string> Expected(string source)
    {
        var expected = new Dictionary<string, string>(StringComparer.Ordinal);
        foreach (var file in new[]{"gn.tsv", "coop.tsv", "map.tsv", "ui.tsv", "company.tsv"})
        {
            foreach (string row in File.ReadAllLines(Path.Combine(source, file), new UTF8Encoding(false, true)))
            {
                if (row.Length == 0) continue;
                string[] cells = row.Split('\t');
                if (cells.Length != 2) throw new FormatException(file);
                string key = cells[0].Replace("\\n", "\n");
                if (!expected.ContainsKey(key)) expected.Add(key, cells[1].Replace("\\n", "\n"));
            }
        }
        if (!expected.ContainsKey("Multiplayer")) expected.Add("Multiplayer", "Сетевая игра");
        if (!expected.ContainsKey("PLAYER")) expected.Add("PLAYER", "ИГРОК");
        return expected;
    }

    private static void Equal(string expected, string actual)
    {
        if (!String.Equals(expected, actual, StringComparison.Ordinal))
            throw new Exception("Expected [" + expected + "] but got [" + actual + "]");
    }
}

// Use the game's real provider in an isolated process. Only its in-memory culture
// field changes. Calling LoadCulture would require the Unity resource loader.
internal sealed class TestProvider : BattleTech.CSVStringsProvider
{
    internal void Select(Culture selection) { culture = selection; }
}
