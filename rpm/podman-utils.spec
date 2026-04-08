Name:           podman-utils
Version:        1.0.0
Release:        1%{?dist}
Summary:        KDE system tray utility for managing rootless Podman and Docker
License:        MIT
URL:            https://example.com
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       bash python3 python3-pyqt6

%description
Utilities to toggle between podman and docker rootless services. Includes a CLI and system tray app.

%prep
%setup -q -c

%install
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/usr/share/podman_utils/icons
mkdir -p %{buildroot}/usr/share/applications/
mkdir -p %{buildroot}/etc/xdg/autostart/
mkdir -p %{buildroot}/usr/share/man/man1

cp -p src/*.py %{buildroot}/usr/share/podman_utils/
cp -p src/desktop/* %{buildroot}/usr/share/applications/
cp -p src/desktop/podman-docker-tray-autostart.desktop %{buildroot}/etc/xdg/autostart/
cp -p src/icons/*.svg src/icons/*.png src/icons/*.ico %{buildroot}/usr/share/podman_utils/icons/
cp -p src/*.1 %{buildroot}/usr/share/man/man1/

# Map extensionaless global commands
ln -sf ../share/podman_utils/podman_docker_cli.py %{buildroot}/usr/bin/podman_docker_cli
ln -sf ../share/podman_utils/podman_docker_tray.py %{buildroot}/usr/bin/podman_docker_tray

%files
/usr/bin/*
/usr/share/podman_utils/
/usr/share/applications/*
/etc/xdg/autostart/*
/usr/share/man/man1/*
