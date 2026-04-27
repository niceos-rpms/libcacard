Name:           libcacard
Epoch:          3
Version:        2.8.1
Release:        1%{?dist}
Summary:        CAC (Common Access Card) library
Summary(ru):    Библиотека CAC (Common Access Card)

License:        LicenseRef-Callaway-LGPLv2+
URL:            https://gitlab.freedesktop.org/spice/libcacard
Source0:        https://www.spice-space.org/download/libcacard/%{name}-%{version}.tar.xz
Source3:        db2.crypt

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Patch0001:      https://src.fedoraproject.org/rpms/libcacard/raw/rawhide/f/libcacard-2.8.1-sort-certificates.patch

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconfig

BuildRequires:  glib2-devel
BuildRequires:  nss-devel
BuildRequires:  pcsc-lite-devel

# RU: Для проверки подписи исходников (если ключ/подпись присутствуют в SOURCES).
# EN: For verifying source signatures (if key/signature are present in SOURCES).
BuildRequires:  gnupg2

# RU: Для тестов (локальные, без сети).
# EN: For tests (local, offline).
BuildRequires:  gnutls-utils
BuildRequires:  nss-tools
BuildRequires:  opensc
BuildRequires:  openssl
BuildRequires:  softhsm

Conflicts:      qemu-common < 2:2.5.0

%description
This library provides emulation of smart cards to a virtual card reader running
in a guest virtual machine.

It implements DoD CAC standard with separate PKI containers (compatible with
coolkey), using certificates read from NSS.

%description -l ru
Библиотека предоставляет эмуляцию смарт-карт для виртуального кардридера,
работающего в гостевой виртуальной машине.

Реализует стандарт DoD CAC с раздельными PKI-контейнерами (совместимо с coolkey),
используя сертификаты, читаемые из NSS.

%package        devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки %{name}
Requires:       %{name}%{?_isa} = %{epoch}:%{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains libraries and header files for developing
applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и элементы разработки для
приложений, использующих %{name}.

%prep
%setup -q
%patch -P 1 -p1 -b .sort-certificates
cp -p %{SOURCE3} tests/

%build
%meson
%meson_build

%check
%meson_test

%install
%meson_install

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc NEWS
%attr(0755,root,root) %{_libdir}/libcacard.so.*

%files -n %{name}-devel
%{_includedir}/cacard
%{_libdir}/libcacard.so
%{_libdir}/pkgconfig/libcacard.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3:2.8.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
