Name:           rootless-podman-docker-gui-switch
Version:        1.0.0
Release:        1%{?dist}
Summary:        VA User Podman Docker Switch system tray utility for managing rootless Podman and Docker
License:        MIT
URL:            https://example.com
Source0:        va-podman-utils-%{version}.tar.gz
BuildArch:      noarch
Requires:       bash python3 python3-pyqt6 rootless-podman-docker-cli-switch = %{version}-%{release}

%package -n rootless-podman-docker-cli-switch
Summary: VA User Podman Docker Switch (CLI Only)
Requires: bash python3

%description -n rootless-podman-docker-cli-switch
A command-line only utility for toggling Podman and Docker rootless endpoints, explicitly designed for headless Linux servers lacking GUI capabilities natively.

%description
A comprehensive utility explicitly designed for managing user-land backend architectures natively on VA environments (VA User Podman Docker Switch). It provides real-time toggling logic and visual system tray widgets for users running rootless Docker or Podman sockets, preventing port overlap and gracefully saving system memory by disabling unused services automatically without root/sudo.

%prep
%setup -q -c

%install
mkdir -p %{buildroot}/usr/bin
mkdir -p %{buildroot}/usr/share/va/podman_utils/icons
mkdir -p %{buildroot}/usr/share/applications/
mkdir -p %{buildroot}/etc/xdg/autostart/
mkdir -p %{buildroot}/usr/share/man/man1

cp -p src/*.py %{buildroot}/usr/share/va/podman_utils/
cp -p src/desktop/* %{buildroot}/usr/share/applications/
cp -p src/desktop/podman-docker-tray-autostart.desktop %{buildroot}/etc/xdg/autostart/
find src/icons/ -maxdepth 1 -type f \( -name "*.svg" -o -name "*.png" -o -name "*.ico" \) -exec cp -p {} %{buildroot}/usr/share/va/podman_utils/icons/ \; || true
cp -p src/*.1 %{buildroot}/usr/share/man/man1/

# Map extensionaless global commands
ln -sf ../share/va/podman_utils/podman_docker_cli.py %{buildroot}/usr/bin/podman_docker_cli
ln -sf ../share/va/podman_utils/podman_docker_tray.py %{buildroot}/usr/bin/podman_docker_tray

%files
/usr/bin/podman_docker_tray
%dir /usr/share/va/
%dir /usr/share/va/podman_utils/
/usr/share/va/podman_utils/podman_docker_tray.py
/usr/share/va/podman_utils/icons/
/usr/share/applications/*
/etc/xdg/autostart/*

%files -n rootless-podman-docker-cli-switch
/usr/bin/podman_docker_cli
%dir /usr/share/va/
%dir /usr/share/va/podman_utils/
/usr/share/va/podman_utils/podman_docker_cli.py
/usr/share/man/man1/*
