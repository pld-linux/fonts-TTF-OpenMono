Summary:	OpenMono - monospace font family for code and terminals
Summary(pl.UTF-8):	OpenMono - rodzina fontów o stałej szerokości do kodu i terminali
Name:		fonts-TTF-OpenMono
Version:	1.001
Release:	1
License:	OFL v1.1
Group:		Fonts
#Source0Download: https://github.com/anomalyco/openmono/releases
Source0:	https://github.com/anomalyco/openmono/releases/download/v%{version}/OpenMonoAll-%{version}.zip
# Source0-md5:	a630253e23223fb8e44af26aa16cc0d2
URL:		https://openmono.com/
BuildRequires:	unzip
Requires(post,postun):	fontpostinst
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		ttffontsdir	%{_fontsdir}/TTF

%description
OpenMono is a monospace family for code and terminals, built on
Iosevka. It has 90 styles: 9 weights, 5 widths, upright and italic.
Code ligatures are on by default, and each ligature keeps its cells,
so columns line up.

%description -l pl.UTF-8
OpenMono to oparta na Iosevce rodzina fontów o stałej szerokości
znaków, przeznaczona do kodu i terminali. Obejmuje 90 stylów: 9
grubości, 5 szerokości, odmianę prostą i kursywę. Ligatury
programistyczne są domyślnie włączone, a każda z nich zajmuje tyle
komórek, ile znaków zastępuje, więc kolumny pozostają wyrównane.

%package kinky
Summary:	OpenMono Kinky - OpenMono with alternate letter shapes
Summary(pl.UTF-8):	OpenMono Kinky - OpenMono z alternatywnymi kształtami liter
Group:		Fonts
Requires(post,postun):	fontpostinst

%description kinky
OpenMono Kinky is OpenMono with alternate shapes of eleven letters as
their default shapes, among them a zero with a tall slash, a
single-storey a and a double-storey g. It is a separate family that
can be installed next to OpenMono.

%description kinky -l pl.UTF-8
OpenMono Kinky to OpenMono, w którym jedenaście liter ma domyślnie
alternatywne kształty, m.in. zero z wysoką ukośną kreską,
jednopiętrowe a i dwupiętrowe g. Jest to osobna rodzina, którą można
zainstalować obok OpenMono.

%package nerd
Summary:	OpenMono Nerd - OpenMono with Nerd Fonts icons for terminals
Summary(pl.UTF-8):	OpenMono Nerd - OpenMono z ikonami Nerd Fonts do terminali
License:	OFL v1.1, MIT, Apache v2.0, CC-BY 4.0, Unlicense, Bitstream Vera
Group:		Fonts
Requires(post,postun):	fontpostinst

%description nerd
OpenMono Nerd is OpenMono with the Nerd Fonts icons, for terminals.
Every character, the icons included, is one cell wide. It comes in
four styles: Regular, Bold, Italic and Bold Italic.

%description nerd -l pl.UTF-8
OpenMono Nerd to OpenMono z ikonami Nerd Fonts, przeznaczony do
terminali. Każdy znak, łącznie z ikonami, zajmuje jedną komórkę.
Dostępne są cztery style: zwykły, pogrubiony, kursywa i pogrubiona
kursywa.

%prep
%setup -q -c

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{ttffontsdir}

cp -p OpenMono-%{version}/ttf/*.ttf \
	OpenMonoKinky-%{version}/ttf/*.ttf \
	OpenMonoNerd-%{version}/ttf/*.ttf \
	$RPM_BUILD_ROOT%{ttffontsdir}

%clean
rm -rf $RPM_BUILD_ROOT

%post
fontpostinst TTF

%postun
fontpostinst TTF

%post kinky
fontpostinst TTF

%postun kinky
fontpostinst TTF

%post nerd
fontpostinst TTF

%postun nerd
fontpostinst TTF

%files
%defattr(644,root,root,755)
%doc OpenMono-%{version}/OFL.txt
%{ttffontsdir}/OpenMono-*.ttf

%files kinky
%defattr(644,root,root,755)
%doc OpenMonoKinky-%{version}/OFL.txt
%{ttffontsdir}/OpenMonoKinky-*.ttf

%files nerd
%defattr(644,root,root,755)
%doc OpenMonoNerd-%{version}/{NERD-FONTS.md,OFL.txt,licenses}
%{ttffontsdir}/OpenMonoNerd-*.ttf
