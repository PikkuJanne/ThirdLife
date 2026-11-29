using System.IO;
using System.Reflection;
using System.Windows;
using System.Windows.Controls;

namespace ThirdLife.UI.Shell;

internal partial class AboutLicencesWindow : Window
{
    private const string ResourcePrefix = "ThirdLife.UI.Legal.";
    private static readonly LegalDocument[] Documents =
    [
        new("Licensing summary", "END-USER-LICENSING-SUMMARY.txt"),
        new("ThirdLife Free Use Licence 1.0", "LICENSE.txt"),
        new("Free use policy", "THIRDLIFE-FREE-USE-POLICY.txt"),
        new("Licensing scope", "LICENSING-SCOPE.txt"),
        new("TRACE copyright notice", "TRACE-COPYRIGHT-NOTICE.txt"),
        new("TRACE rights and use terms v1.1", "TRACE-RIGHTS-AND-USE-TERMS-v1.1.txt"),
        new("TRACE ThirdLife addendum", "TRACE-THIRDLIFE-ADDENDUM-v1.0.txt"),
        new("TRACE asset schedule", "TRACE-ASSET-SCHEDULE.json"),
        new("Prior permissions", "PRIOR-PERMISSIONS.json"),
        new("Third-party notices", "THIRD-PARTY-NOTICES.txt"),
    ];

    private sealed record LegalDocument(string Title, string FileName)
    {
        public override string ToString() => Title;
    }

    internal AboutLicencesWindow(Window owner)
    {
        InitializeComponent();
        Owner = owner;
        Width = Math.Max(MinWidth, Math.Min(Width, SystemParameters.WorkArea.Width));
        Height = Math.Max(MinHeight, Math.Min(Height, SystemParameters.WorkArea.Height));
        if (Application.Current is not App)
        {
            foreach (var dictionary in owner.Resources.MergedDictionaries)
            {
                Resources.MergedDictionaries.Add(dictionary);
            }
        }

        var assembly = typeof(AboutLicencesWindow).Assembly;
        var version = assembly.GetCustomAttribute<AssemblyInformationalVersionAttribute>()?.InformationalVersion;
        var publisher = assembly.GetCustomAttribute<AssemblyCompanyAttribute>()?.Company;
        ProductDetails.Text = $"ThirdLife Setup Core {version}\nOfficial publisher {publisher}";
        LegalDocumentChoice.ItemsSource = Documents;
        LegalDocumentChoice.SelectedIndex = 0;
    }

    private void ChangeDocument(object sender, SelectionChangedEventArgs e)
    {
        if (LegalDocumentChoice.SelectedItem is not LegalDocument document)
        {
            return;
        }

        using var stream = typeof(AboutLicencesWindow).Assembly.GetManifestResourceStream(ResourcePrefix + document.FileName);
        if (stream is null)
        {
            LegalText.Text = "This local document is missing. Use the legal files supplied with your copy of ThirdLife.";
        }
        else
        {
            using var reader = new StreamReader(stream);
            LegalText.Text = reader.ReadToEnd();
        }

        LegalText.Select(0, 0);
        LegalText.ScrollToHome();
    }
}
