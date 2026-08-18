Name:       elasticMem
Version:    v1.0.0
Release:    2
Summary:    User-space memory proactive reclaimer service
License:    MulanPSL2
URL:        https://gitcode.com/openeuler/%{name}
Source0:    %{name}-%{version}.tar.gz

%global debug_package %{nil}

%global _unitdir /usr/lib/systemd/system

Requires:      numactl-libs systemd

%description
elasticMem is a user-space memory proactive reclaimer service for openEuler.
It supports two mutually exclusive tuning strategies: parallel tuning (paral)
and lightweight tuning (light), providing capabilities such as memory
migration, CPU sampling monitoring, and whitelist filtering.

%prep
%autosetup -n %{name}-%{version}

%build
# Prebuilt binary package. Nothing to build.

%install
install -D -m 0755 bin/elasticMem                   %{buildroot}%{_bindir}/elasticMem
install -D -m 0644 config/elasticMem.service        %{buildroot}%{_unitdir}/elasticMem.service
install -D -m 0640 config/elasticMem.ini            %{buildroot}%{_sysconfdir}/elasticMem.ini
install -D -m 0644 config/elasticMem.logrotate      %{buildroot}%{_sysconfdir}/logrotate.d/elasticMem
mkdir -p %{buildroot}%{_localstatedir}/log/elasticMem

#%preun
#%systemd_preun elasticMem.service

#%post
#%systemd_post elasticMem.service

%post
systemctl daemon-reload >/dev/null 2>&1 || :

%preun
if [ $1 -eq 0 ]; then
    systemctl stop elasticMem.service >/dev/null 2>&1 || :
fi

%postun
systemctl daemon-reload >/dev/null 2>&1 || :

%files
%license LICENSE
%doc README.md
%attr(0750, root, root) %{_bindir}/elasticMem
%attr(0644, root, root) %{_unitdir}/elasticMem.service
%attr(0640, root, root) %{_sysconfdir}/elasticMem.ini
%attr(0644, root, root) %{_sysconfdir}/logrotate.d/elasticMem
%attr(0750, root, root) %{_localstatedir}/log/elasticMem

%changelog
* Wed Jun 03 2026 wangyi <wangyi395@huawei.com> - v1.0.0-2
- Package prebuilt binary

* Tue May 19 2026 fly_1997 <flylove7@outlook.com> - v1.0.0-1
- Package init

