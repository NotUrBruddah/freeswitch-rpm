# freeswitch-rpm

FreeSWITCH Build Artifacts & Packages (EL8 / EL9 x86_64)

Репозиторий для хранения готовых RPM-пакетов, скомпилированных библиотек и вспомогательных артефактов для сборки и развёртывания FreeSWITCH на Enterprise Linux 8 (CentOS 8 / RHEL 8 / Rocky / AlmaLinux 8) и Enterprise Linux 9 (RHEL 9 / Rocky / AlmaLinux 9) под архитектуру x86_64.

Содержимое репозитория

В репозитории хранятся артефакты, необходимые как для сборки самого FreeSWITCH из исходников (-devel пакеты, спецификации), так и для его установки в целевое окружение:
• Основные пакеты FreeSWITCH: бинарные RPM-пакеты ядра и модулей (freeswitch, freeswitch-devel, mod_*).
• Внешние зависимости (библиотеки): предварительно собранные пакеты и библиотеки, отсутствующие или устаревшие в стандартных репозиториях EL8/EL9:
	• sofia-sip / sofia-sip-devel
	• spandsp / spandsp-devel (v3.x)
	• libks / libks2
	• libsrtp2 / libsrtp2-devel
	• libsignalwire (отсутствует и к сборке не планируется)
• Сборочные файлы (опционально): .spec-файлы, патчи и Dockerfile для воспроизводимой сборки через rpmbuild или mock.

Структура каталогов

ASCII
.
├── el8/
│   └── x86_64/
│       ├── deps/          # Скомпилированные зависимости (sofia-sip, spandsp, libks, libsrtp2 и др.)
│       ├── freeswitch/    # Основные RPM-пакеты FreeSWITCH и модулей
├── el9/
│   └── x86_64/
│       ├── deps/          # Зависимости под EL9
│       ├── freeswitch/    # Основные RPM-пакеты FreeSWITCH под EL9
├── specs/                 # RPM spec-файлы и патчи для сборки
│   └── el8/
│   └── el9/
└── README.md


Примечание

• Архитектура: только x86_64.
• Дополнительные репозитории: для разрешения системных зависимостей (например, ffmpeg-devel, opus-devel, ldns-devel) на целевой системе должны быть подключены EPEL и PowerTools (для EL8) / CRB (для EL9).
• OpenSSL: пакеты для EL8 собраны под OpenSSL 1.1.1, пакеты для EL9 — под OpenSSL 3.0.
• RPM-пакет freeswitch модержит помимо основного артефакта сборки так же и некоторые mod_ (.so)

TO_DO
• модифицировать spec для разделения модулей по пакетам
• расширить число модулей
• расширить число версий
• сгенерировать repodata и автоматизировать его