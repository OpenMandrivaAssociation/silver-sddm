Name: silver-sddm
Version: 1.0.0
Release: 1
License: GPL-2.0
Group: Graphical desktop/SonicDE
Summary: SonicDE SDDM Login theme
Url: https://github.com/Sonic-DE/silver-sddm/
Source0: %url/archive/refs/tags/%version.tar.gz#/%name-%version.tar.gz
BuildArch:	noarch

Requires: sddm

%description
Sonic Silver is an SDDM theme fork based on 
the AndromiX-SDDM-Theme project by Ziednaga, with fixes.

%prep
%autosetup -p1
find . -type f | xargs chmod 0644

%install
mkdir -p %{buildroot}%{_datadir}/sddm/themes
cp -rf Sonic-Silver %{buildroot}%{_datadir}/sddm/themes/
cp -rf Sonic-Silver-Light %{buildroot}%{_datadir}/sddm/themes/

%files
%doc CHANGELOG README.md
%license LICENSE.md
%{_datadir}/sddm/themes/Sonic-Silver*
