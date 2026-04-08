# Podman & Docker User Utilities

A highly integrated set of utilities that strictly manages and toggles the rootless endpoints of Podman and Docker in the user space (`systemctl --user`). 

The application is built primarily for KDE, providing a robust command-line foundation and a lightweight system tray visualization application that reflects real-time polling statuses.

## Features

- **CLI Backend** (`podman_docker_cli.py`): Manages the start and stop functionalities of the socket and service layers for Docker and Podman in user-land mutually or inclusively.
- **System Tray application** (`podman_docker_tray.py`): A background PyQt6 application that displays an icon indicating which engine(s) are active and provides a right-click drop-down toggler.
- **Menu Entry Shims**: `.desktop` application launchers mapped to KDE launcher menus to manually select the active engines straight from your applications panel.

## Usage

### Command Line Interactivity
Use the `podman_docker_cli.py` to enact toggles globally or in scripts:
```bash
podman_docker_cli --podman-only
podman_docker_cli --docker-only
podman_docker_cli --both-enabled
podman_docker_cli --both-disabled

# Get JSON formatted state
podman_docker_cli --status
```
For manual documentation:
```bash
man podman_docker_cli
```

### Background Service Toggling
Simply run or execute `podman_docker_tray`. 
If you are properly using KDE or a desktop environment that respects Wayland `.desktop` system tray integration protocols, you will instantly notice the status update on your top/bottom navigation panels. 
By clicking the visual icon on your tray, you can directly invoke the `ON/OFF` switch mechanisms. 

---

## Developer Notes

### Native Packaging
This toolkit ships with full native integration configurations.

**Testing the Tray App Locally**
To test the PyQt6 tray widget prior to deployment from your local repository, simply execute it from your terminal:
```bash
./src/podman_docker_tray.py
```
*Note: Make sure `python3-pyqt6` is installed on your development machine.*

**Debian (.deb)**
The overarching `podman-utils` architecture depends entirely on Python3 and PyQt6 natively. Therefore, `dpkg` works independently of standard `C` builds.
```bash
dpkg-buildpackage -us -uc
```
- A man page is sourced natively using `debian/podman-utils.manpages`.
- Custom KDE launcher files and user-space icon SVGs are handled securely by standard `dh_install`.

**Redhat Build Tooling (.rpm)**
The `rpm/` subdirectory handles standard RPM specifications. `rpmbuild` will require a natively compiled `tar.gz` payload configured as `Source0`. 
```bash
# Scaffold target directory manually
mkdir -p build_rpm/{BUILD,RPMS,SOURCES,SPECS,SRPMS}

# Compress the source manually to preprpm
tar -czvf build_rpm/SOURCES/podman-utils-1.0.0.tar.gz src/ rpm/ debian/
cp rpm/podman-utils.spec build_rpm/SPECS/

# Trigger macro parsing
rpmbuild --define "_topdir $PWD/build_rpm" -ba build_rpm/SPECS/podman-utils.spec
```

### Application Structure Restrictions
- Ensure all SVGs for the daemon reside explicitly in `src/icons/` so the un-bundled installer script can resolve icons in place relative to its `__file__` OS module lookup. 
- KDE autostart is natively managed by translating `.desktop` files toward `/etc/xdg/autostart` using the installer package (No user-interactive linking required).

## License & Copyright

**MIT License**
Copyright (c) 2026 Gerald Staruiala

### Trademarks & Assets
- **Docker** and the Docker logo are trademarks or registered trademarks of Docker, Inc. in the United States and/or other countries. Docker, Inc. and other parties may also have trademark rights in other terms used herein.
- **Podman** and the Podman logo are trademarks or registered trademarks of Red Hat, Inc. or its subsidiaries in the United States and other countries.
- All other SVGs, `.ico` images, and visual assets belong entirely to their respective original owners.
