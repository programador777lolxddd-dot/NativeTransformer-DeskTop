Name: native-transformer
Version: 1.0.3
Release: 1%{?dist}
Summary: NativeTransformer Desktop
License: Apache-2.0
URL: https://github.com/programador777lolxddd-dot/NativeTransformer-DeskTop
Source0: %{url}/archive/refs/tags/v%{version}.tar.gz
Source1: native-transformer-%{version}-vendor.tar.gz

BuildRequires: cargo
BuildRequires: rust
BuildRequires: gcc
BuildRequires: pkgconf-pkg-config
BuildRequires: gtk3-devel
BuildRequires: webkit2gtk4.1-devel
BuildRequires: libsoup3-devel
BuildRequires: libappindicator-gtk3-devel
BuildRequires: librsvg2-devel
BuildRequires: openssl-devel
BuildRequires: python3
BuildRequires: python3-pillow
BuildRequires: desktop-file-utils

%description
NativeTransformer Desktop, a desktop application built with Rust and Tauri.

%prep
%setup -q -n NativeTransformer-DeskTop-%{version}
tar -xf %{SOURCE1} -C src-tauri
python3 -c "import re,base64,pathlib; s=pathlib.Path('NativeTransformer.html').read_text(encoding='utf-8'); pathlib.Path('logo.png').write_bytes(base64.b64decode(re.search(r'data:image/png;base64,([A-Za-z0-9+/=]+)',s).group(1)))"
mkdir -p src-tauri/icons
python3 -c "from PIL import Image; im=Image.open('logo.png').convert('RGBA'); im.resize((32,32)).save('src-tauri/icons/32x32.png'); im.resize((128,128)).save('src-tauri/icons/128x128.png'); im.resize((256,256)).save('src-tauri/icons/128x128@2x.png'); im.save('src-tauri/icons/icon.ico')"

%build
cd src-tauri
cargo build --release --offline --locked --features tauri/custom-protocol

%install
install -Dm755 src-tauri/target/release/native-transformer %{buildroot}%{_bindir}/native-transformer
install -Dm644 src-tauri/icons/128x128.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/top.pxio.nativetransformer.png
mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/top.pxio.nativetransformer.desktop <<'EOF'
[Desktop Entry]
Name=NativeTransformer Desktop
Exec=native-transformer
Icon=top.pxio.nativetransformer
Type=Application
Terminal=false
Categories=Utility;
EOF
desktop-file-validate %{buildroot}%{_datadir}/applications/top.pxio.nativetransformer.desktop

%files
%license LICENSE
%{_bindir}/native-transformer
%{_datadir}/applications/top.pxio.nativetransformer.desktop
%{_datadir}/icons/hicolor/128x128/apps/top.pxio.nativetransformer.png
