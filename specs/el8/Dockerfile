FROM rockylinux:8.10

# Обновление списка repo
#RUN sed -i s/mirror.centos.org/vault.centos.org/g /etc/yum.repos.d/CentOS-*.repo
#RUN sed -i s/^#.*baseurl=http/baseurl=http/g /etc/yum.repos.d/CentOS-*.repo
#RUN sed -i s/^mirrorlist=http/#mirrorlist=http/g /etc/yum.repos.d/CentOS-*.repo
RUN yum clean all && yum makecache

COPY libks-fix-rpm-release.patch /tmp
COPY spandsp.spec /tmp
COPY libsrtp2.spec /tmp
COPY sofia-sip.spec /tmp
COPY freeswitch.spec /tmp

#Каталог выходных артефактов
RUN rm -rf /output && mkdir -p /output
#Очищаем каталог сборки если есть
RUN rm -rf ~/rpmbuild

# Обновление системы установка необходимого
RUN yum update -y \
&& yum install -y epel-release rpmdevtools rpmlint mc bash yum-utils git wget \
&& yum groupinstall 'Development Tools' -y \
&& yum install -y epel-rpm-macros

# =====================================
# Производим сборку signalware/libks
# Доставим зависимости
RUN yum install -y cmake libuuid-devel libatomic openssl-devel
# Клонируем репозиторий (если точнее сборка из из коммита ea951fbe7773f24e1c58917b84ca88672296fcca)
# Переключаемся на нужный коммит
RUN mkdir /libks && cd /libks \
&& git init \
&& git remote add origin https://github.com/signalwire/libks.git \
&& git fetch --depth 1 origin "ea951fbe7773f24e1c58917b84ca88672296fcca" \
&& git checkout FETCH_HEAD
# Патчим проблемное место в файле CMakeLists.txt
RUN cd /libks && patch -p1 -N --batch < /tmp/libks-fix-rpm-release.patch
# Производим сборку
RUN cd /libks && rm -rf CMakeCache.txt CMakeFiles _CPack_Packages \
&& cmake . -DCMAKE_BUILD_TYPE=Release -DCMAKE_EXE_LINKER_FLAGS="-pthread" -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib64 -DCMAKE_SKIP_RPATH=ON \
&& make package
# Переносим собранное из локального каталога в выходной каталог
RUN cp -rf /libks/_CPack_Packages/x86_64/RPM/RPMS/* /output \
&& cp -f /libks/_CPack_Packages/x86_64/RPM/SPECS/libks2.spec /output
# Подчищаем каталог сборки
RUN rm -rf /libks
# =====================================

# =====================================
# Производим сборку cisco/libsrtp2
# Создаем дерево для сборки RPM и забираем spec
RUN rpmdev-setuptree && cp /tmp/libsrtp2.spec ~/rpmbuild/SPECS
# Проверяем спецификацию пакетов
#RUN rpmlint ~/rpmbuild/SPECS/libsrtp2.spec
# Устанавливаем зависимости для сборки
RUN dnf install -y dnf-plugins-core epel-release && \
    dnf config-manager --set-enabled powertools
RUN yum-builddep -y ~/rpmbuild/SPECS/libsrtp2.spec
# Собираем пакет
RUN spectool -g -R ~/rpmbuild/SPECS/libsrtp2.spec
RUN rpmbuild -ba ~/rpmbuild/SPECS/libsrtp2.spec
# Складываем собранные RPM-файлы в общедоступный объём
RUN cp -rf ~/rpmbuild/RPMS/x86_64/* /output && cp -f ~/rpmbuild/SPECS/libsrtp2.spec /output
# Подчищаем каталог сборки
RUN rm -rf ~/rpmbuild
# =====================================

# =====================================

# =====================================
# Производим сборку freeswitch/spandsp
# Создаем дерево для сборки RPM и забираем spec
RUN rpmdev-setuptree && cp /tmp/spandsp.spec ~/rpmbuild/SPECS
# Проверяем спецификацию пакетов
#RUN rpmlint ~/rpmbuild/SPECS/spandsp.spec
# Устанавливаем зависимости для сборки
RUN dnf install -y dnf-plugins-core epel-release && \
    dnf config-manager --set-enabled powertools
RUN yum-builddep -y ~/rpmbuild/SPECS/spandsp.spec
# Собираем пакет
RUN spectool -g -R ~/rpmbuild/SPECS/spandsp.spec
RUN rpmbuild -ba ~/rpmbuild/SPECS/spandsp.spec
# Складываем собранные RPM-файлы в общедоступный объём
RUN cp -rf ~/rpmbuild/RPMS/x86_64/* /output && cp -f ~/rpmbuild/SPECS/spandsp.spec /output
# Подчищаем каталог сборки
RUN rm -rf ~/rpmbuild
# =====================================

# =====================================
# Производим сборку freeswitch/sofia-sip
# Создаем дерево для сборки RPM и забираем spec
RUN rpmdev-setuptree && cp /tmp/sofia-sip.spec ~/rpmbuild/SPECS
#Исправляем кривой линк в спек-файле
RUN sed -i 's|^Source0:.*|Source0: https://github.com/freeswitch/sofia-sip/archive/refs/tags/v%{version}.tar.gz#/sofia-sip-%{version}.tar.gz|' ~/rpmbuild/SPECS/sofia-sip.spec
# Проверяем спецификацию пакетов
#RUN rpmlint ~/rpmbuild/SPECS/sofia-sip.spec
# Устанавливаем зависимости для сборки
RUN yum-builddep -y ~/rpmbuild/SPECS/sofia-sip.spec
# Собираем пакет
RUN spectool -g -R ~/rpmbuild/SPECS/sofia-sip.spec
RUN rpmbuild -ba ~/rpmbuild/SPECS/sofia-sip.spec
# Складываем собранные RPM-файлы в общедоступный объём
RUN cp -rf ~/rpmbuild/RPMS/x86_64/* /output && cp -f ~/rpmbuild/SPECS/sofia-sip.spec /output
# Подчищаем каталог сборки
RUN rm -rf ~/rpmbuild
# =====================================

# =====================================
# Производим сборку signalware/freeswitch
# Создаем дерево для сборки RPM и забираем spec
RUN rpmdev-setuptree && cp /tmp/freeswitch.spec ~/rpmbuild/SPECS
# Качаем исходники
RUN wget -O ~/rpmbuild/SOURCES/freeswitch-1.11.5.tar.gz https://github.com/signalwire/freeswitch/archive/refs/tags/v1.11.5.tar.gz
# Устанавливаем зависимости для сборки
RUN cd /output && yum -y install *.rpm
RUN dnf -y install --nogpgcheck \
https://mirrors.rpmfusion.org/free/el/rpmfusion-free-release-8.noarch.rpm \
https://mirrors.rpmfusion.org/nonfree/el/rpmfusion-nonfree-release-8.noarch.rpm
RUN yum-builddep -y ~/rpmbuild/SPECS/freeswitch.spec
# Собираем пакет
RUN spectool -g -R ~/rpmbuild/SPECS/freeswitch.spec
RUN rpmbuild -bb ~/rpmbuild/SPECS/freeswitch.spec
# Складываем собранные RPM-файлы в общедоступный объём
RUN cp -rf ~/rpmbuild/RPMS/x86_64/* /output && cp -f ~/rpmbuild/SPECS/freeswitch.spec /output && cp -f ~/rpmbuild/BUILD/freeswitch-1.11.5/modules.conf /output
# Подчищаем каталог сборки
RUN rm -rf ~/rpmbuild
# =====================================


CMD ["tail", "-f", "/dev/null"]
