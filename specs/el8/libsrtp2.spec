Name:           libsrtp2
Version:        2.8.3
Release:        1%{?dist}
Summary:        Secure Real-Time Transport Protocol (SRTP) library v2
License:        BSD-3-Clause
URL:            https://github.com/cisco/libsrtp
Source0:        https://github.com/cisco/libsrtp/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  openssl-devel >= 1.1.1

%description
libsrtp is Cisco's implementation of the Secure Real-time Transport
Protocol (SRTP), the Universal Security Transform (UST), and a
supporting cryptographic kernel.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       openssl-devel%{?_isa}
Requires:       pkgconfig
Provides:       libsrtp-devel = %{version}-%{release}

%description devel
This package contains header files, pkg-config metadata, and shared
library symlinks required to build applications (such as FreeSWITCH)
against %{name}.

%prep
%autosetup -n libsrtp-%{version}

%build
%configure \
    --with-crypto-library=openssl \
    --disable-pcap
%make_build shared_library

%install
%make_install
# Удаляем статическую библиотеку, если она случайно попала в buildroot
rm -f %{buildroot}%{_libdir}/*.a

%check
LD_LIBRARY_PATH="%{buildroot}%{_libdir}:$(pwd):$(pwd)/.libs" make runtest

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc CHANGES README.md
%{_libdir}/libsrtp2.so.*

%files devel
%doc doc/*.txt
%{_includedir}/srtp2/
%{_libdir}/libsrtp2.so
%{_libdir}/pkgconfig/libsrtp2.pc

%changelog
* Tue Dec 15 2026 Builder <builder@localhost> - 2.8.3-1
- Adapted spec for CentOS 8 with OpenSSL 1.1.1 backend for FreeSWITCH