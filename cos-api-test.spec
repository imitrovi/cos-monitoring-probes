Name:           cos-api-test
Version:        0.1.0
Release:        1%{?dist}
Summary:        COS API monitoring probe

License:        ASL 2.0
BuildArch:      x86_64

BuildRequires: python3.12
BuildRequires: python3.12-pip
BuildRequires: python3.12-devel
BuildRequires: patchelf
BuildRequires: gcc
BuildRequires: gcc-c++

%description
Probe used to test COS API availability.

%global __strip /bin/true
%global debug_package %{nil}

%install
mkdir -p %{buildroot}/usr/libexec/argo/probes/cos_api_test
install -m 755 %{_sourcedir}/build/launcher.bin \
    %{buildroot}/usr/libexec/argo/probes/cos_api_test/cos_api_test

%files
/usr/libexec/argo/probes/cos_api_test/cos_api_test

%changelog
* Wed Mar 18 2026 SRCE
- Initial package
