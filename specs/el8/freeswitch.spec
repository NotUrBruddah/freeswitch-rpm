Name:           freeswitch
Version:        1.11.5
Release:        1%{?dist}
Summary:        FreeSWITCH Open Source Softswitch
License:        MPL-1.1
URL:            https://freeswitch.org
Source0:        %{name}-%{version}.tar.gz

# Отключаем сборку debuginfo и проверку RPATH
%global debug_package %{nil}
%global _lto_cflags %{nil}
%global __brp_check_rpaths %{nil}

# --- ЗАВИСИМОСТИ ДЛЯ СБОРКИ (проверяются при rpmbuild) ---
BuildRequires:  gcc, gcc-c++, make, autoconf, automake, libtool, pkgconfig
BuildRequires:  nasm, yasm
BuildRequires:  openssl-devel, libuuid-devel, sqlite-devel, libcurl-devel, pcre-devel
BuildRequires:  speex-devel, speexdsp-devel, ldns-devel, libedit-devel
BuildRequires:  libsndfile-devel, libtiff-devel, libjpeg-turbo-devel, libpng-devel
BuildRequires:  lua-devel, opus-devel, libpq-devel, unixODBC-devel
BuildRequires:  zlib-devel, bzip2-devel, ncurses-devel, miniupnpc-devel
BuildRequires:  libsrtp2-devel >= 2.1.0
BuildRequires:  chrpath
# Зависимости для дополнительных модулей
BuildRequires:  alsa-lib-devel, portaudio-devel, libshout-devel, lame-devel, mpg123-devel
BuildRequires:  python3-devel, perl-devel, perl-ExtUtils-Embed, swig
BuildRequires:  mariadb-connector-c-devel, hiredis-devel, libmemcached-devel
BuildRequires:  zeromq-devel, librabbitmq-devel, libyaml-devel, lksctp-tools-devel
BuildRequires:  openldap-devel, net-snmp-devel, libtheora-devel, libvorbis-devel, libogg-devel
BuildRequires:  libnatpmp-devel, ffmpeg-devel
BuildRequires:  libks2, spandsp4-devel, sofia-sip-devel

# --- ЗАВИСИМОСТИ ДЛЯ УСТАНОВКИ (проверяются при dnf install на целевом сервере) ---
Requires(pre):  shadow-utils
Requires:       openssl, libuuid, sqlite, libcurl, pcre
Requires:       speex, speexdsp, ldns, libedit, libsndfile, opus
Requires:       libpq, unixODBC, lua, miniupnpc, libnatpmp
Requires:       libsrtp2 >= 2.1.0
Requires:       ffmpeg
# Самосборные runtime-пакеты (если ставили их через RPM)
Requires:       libks2, spandsp4, sofia-sip

%description
FreeSWITCH open source telephony platform.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description devel
Header files and libraries for developing FreeSWITCH modules.

%prep
%setup -q

%build
./bootstrap.sh -j

# Подавляем предупреждение unused-variable только в 237-й строке test_avformat.c
sed -i '237s/int i = 0;/int i = 0; (void)i;/' src/mod/applications/mod_av/test/test_avformat.c

# Если вы хотите включить ВСЕ модули, раскомментируйте нужные в modules.conf
# (Внимание: проприетарные/устаревшие модули вроде mod_com_g729 или mod_sangoma_codec без SDK не соберутся)
# sed -i 's|^#\(applications/mod_\)|\1|' modules.conf

# Отключаем mod_signalwire, если не собирали signalwire-c
sed -i 's|^applications/mod_signalwire|#applications/mod_signalwire|' modules.conf

export CFLAGS="%{optflags} -Wno-error=deprecated-declarations -Wno-error=format-truncation"
export CXXFLAGS="%{optflags} -Wno-error=deprecated-declarations"

%configure \
    --prefix=/usr \
    --libdir=%{_libdir} \
    --sysconfdir=/etc/freeswitch \
    --localstatedir=/var \
	--includedir=%{_includedir}/freeswitch \
    --with-rundir=/run/freeswitch \
    --with-logfiledir=/var/log/freeswitch \
    --with-dbdir=/var/lib/freeswitch/db \
    --with-htdocsdir=/var/www/freeswitch \
    --with-soundsdir=/usr/share/freeswitch/sounds \
    --with-grammardir=/usr/share/freeswitch/grammar \
    --with-scriptdir=/usr/share/freeswitch/scripts \
    --with-modinstdir=%{_libdir}/freeswitch/mod \
    --enable-core-pgsql-support \
    --enable-core-odbc-support

make %{?_smp_mflags}

%install
make DESTDIR=%{buildroot} install

mkdir -p %{buildroot}/run/freeswitch
mkdir -p %{buildroot}/var/log/freeswitch
mkdir -p %{buildroot}/var/lib/freeswitch/db

find %{buildroot} -name '*.la' -delete

# Запускаем chrpath для каждого файла отдельно (\;), чтобы скрипты не прерывали цикл
find %{buildroot}%{_bindir} %{buildroot}%{_libdir} -type f -exec chrpath -d {} \; 2>/dev/null || true

%pre
getent group freeswitch >/dev/null || groupadd -r freeswitch
getent passwd freeswitch >/dev/null || useradd -r -g freeswitch -d /var/lib/freeswitch -s /sbin/nologin -c "FreeSWITCH" freeswitch
exit 0

%post
/sbin/ldconfig
chown -R freeswitch:freeswitch /etc/freeswitch /var/log/freeswitch /var/lib/freeswitch /run/freeswitch

%postun
/sbin/ldconfig

%files
%config(noreplace) /etc/freeswitch
%{_bindir}/*
%{_libdir}/libfreeswitch.so*
%{_libdir}/freeswitch
%{_libdir}/pkgconfig/freeswitch.pc
/usr/share/freeswitch
/var/www/freeswitch
%dir %attr(0750,freeswitch,freeswitch) /var/log/freeswitch
%attr(-,freeswitch,freeswitch) /var/lib/freeswitch
%dir %attr(0750,freeswitch,freeswitch) /run/freeswitch

%files devel
%{_includedir}/freeswitch/*

%changelog
* Mon Dec 14 2026 Builder <builder@localhost> - 1.11.5-1.el8 / 1.11.5-1.el9
- Custom build from master