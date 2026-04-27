%ifarch aarch64
%global         drm_renderers   asahi,msm
%endif

Name:           virglrenderer
Version:        1.2.0
Release:        1%{?dist}
Summary:        Virgl rendering library
Summary(ru):    Библиотека рендеринга Virgl

License:        MIT
URL:            https://gitlab.freedesktop.org/virgl/virglrenderer
Source0:        https://gitlab.freedesktop.org/virgl/virglrenderer/-/archive/%{version}/virglrenderer-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  python3
BuildRequires:  python3-PyYAML
BuildRequires:  libva-devel
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libdrm)

# RU: Vulkan-зависимости сознательно отключены в исходном spec.
# EN: Vulkan dependencies are intentionally disabled in the original spec.
# BuildRequires:  vulkan-loader-devel

%description
The virglrenderer library is used by QEMU to implement 3D GPU support for
virtio-gpu.

%description -l ru
Библиотека virglrenderer используется QEMU для реализации поддержки 3D-GPU для
virtio-gpu.

%package        devel
Summary:        Development files for Virgl renderer
Summary(ru):    Файлы для разработки Virgl
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files and pkg-config metadata for developing applications that use
virglrenderer.

%description -l ru -n %{name}-devel
Заголовочные файлы и метаданные pkg-config для разработки приложений,
использующих virglrenderer.

%package        test-server
Summary:        Testing server for Virgl renderer
Summary(ru):    Тестовый сервер Virgl
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-test-server
A test server that can be used with the Mesa virgl driver to test virgl
rendering without QEMU.

%description -l ru -n %{name}-test-server
Тестовый сервер, который можно использовать вместе с драйвером Mesa virgl для
проверки рендеринга virgl без QEMU.

%prep
%autosetup -p1 -n virglrenderer-%{version}

%build
%meson \
    %{?drm_renderers:-Ddrm-renderers=%{drm_renderers}} \
    -Dvideo=true \
    -Dvenus=false
%meson_build

%install
%meson_install

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} %{buildroot}/*

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/libvirglrenderer.so.1{,.*}
# %{_libexecdir}/virgl_render_server

%files -n %{name}-devel
%dir %{_includedir}/virgl
%{_includedir}/virgl/*
%{_libdir}/libvirglrenderer.so
%{_libdir}/pkgconfig/virglrenderer.pc

%files -n %{name}-test-server
%{_bindir}/virgl_test_server

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
