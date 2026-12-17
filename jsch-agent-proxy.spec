%{?_javapackages_macros:%_javapackages_macros}
Name:           jsch-agent-proxy
Version:        0.0.9
Release:        1
Group:		Development/Java
Summary:        Proxy to ssh-agent and Pageant in Java
License:        BSD
URL:            https://www.jcraft.com/jsch-agent-proxy/
BuildArch:      noarch

Source0:        https://github.com/ymnk/jsch-agent-proxy/archive/12c3d64fc2b0a4fd37659369edfdee26e48954e2.tar.gz#/%{name}-%{version}.tar.gz
Patch0:         jsch-agent-proxy-0.0.9-system-deps.patch

BuildRequires:  java-current-devel
BuildRequires:  maven
BuildRequires:  sysjar
BuildRequires:  javapackages-common
BuildRequires:  javapackages-filesystem
BuildRequires:  mvn(com.github.mwiede:jsch)
BuildRequires:  mvn(org.apache.maven.plugins:maven-compiler-plugin)
BuildRequires:  mvn(org.apache.maven.plugins:maven-jar-plugin)
BuildRequires:  mvn(net.java.dev.jna:jna)
BuildRequires:  mvn(net.java.dev.jna:platform)
BuildRequires:  mvn(org.sonatype.oss:oss-parent:pom:)

%description
jsch-agent-proxy is a proxy program to OpenSSH ssh-agent and Pageant
included Putty.  It will be easily integrated into JSch, and users
will be allowed to use those programs in authentications.  This
software has been developed for JSch, but it will be easily applicable
to other ssh2 implementations in Java.  This software is licensed
under BSD style license.

%package connector-factory
Summary:        Connector factory for jsch-agent-proxy

%description connector-factory
%{summary}.

%package core
Summary:        jsch-agent-proxy core module

%description core
%{summary}.

%package jsch
Summary:        JSch connector for jsch-agent-proxy

%description jsch
%{summary}.

%package pageant
Summary:        Pageant connector for jsch-agent-proxy

%description pageant
%{summary}.

%package sshagent
Summary:        ssh-agent connector for jsch-agent-proxy

%description sshagent
%{summary}.

%package usocket-jna
Summary:        USocketFactory implementation using JNA

%description usocket-jna
%{summary}.

%package usocket-nc
Summary:        USocketFactory implementation using Netcat

%description usocket-nc
%{summary}.

%prep
%setup -q -n jsch-agent-proxy-12c3d64fc2b0a4fd37659369edfdee26e48954e2
%patch 0 -p1
# aarch64 has only maven-javadoc-plugin 2.10.1, and that build cannot
# be installed. The jars do not need generated javadoc.
%pom_remove_plugin org.apache.maven.plugins:maven-javadoc-plugin

%build
# Cooker does not ship xmvn. sysjar builds against the system jars.
%sysjar_mvn package

%install
# The parent is a pom-packaged artifact. Ship it with the core module.
sysjar install --buildroot %{buildroot} \
    --artifact pom.xml \
    --artifact jsch-agent-proxy-core/pom.xml \
    --filelist .mfiles-jsch.agentproxy.core
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-connector-factory/pom.xml \
    --filelist .mfiles-jsch.agentproxy.connector-factory
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-jsch/pom.xml \
    --filelist .mfiles-jsch.agentproxy.jsch
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-pageant/pom.xml \
    --filelist .mfiles-jsch.agentproxy.pageant
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-sshagent/pom.xml \
    --filelist .mfiles-jsch.agentproxy.sshagent
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-usocket-jna/pom.xml \
    --filelist .mfiles-jsch.agentproxy.usocket-jna
sysjar install --buildroot %{buildroot} \
    --artifact jsch-agent-proxy-usocket-nc/pom.xml \
    --filelist .mfiles-jsch.agentproxy.usocket-nc

%files core -f .mfiles-jsch.agentproxy.core
%doc README README.md
%doc LICENSE.txt

%files connector-factory -f .mfiles-jsch.agentproxy.connector-factory
%files jsch -f .mfiles-jsch.agentproxy.jsch
%files pageant -f .mfiles-jsch.agentproxy.pageant
%files sshagent -f .mfiles-jsch.agentproxy.sshagent
%files usocket-jna -f .mfiles-jsch.agentproxy.usocket-jna
%files usocket-nc -f .mfiles-jsch.agentproxy.usocket-nc

%changelog
* Sun Jun 08 2014 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 0.0.7-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_21_Mass_Rebuild

* Tue Mar 04 2014 Stanislav Ochotnicky <sochotnicky@redhat.com> - 0.0.7-5
- Use Requires: java-headless rebuild (#1067528)

* Tue Jan  7 2014 Mikolaj Izdebski <mizdebsk@redhat.com> - 0.0.7-4
- Enable trilead-ssh2 module

* Mon Jan  6 2014 Mikolaj Izdebski <mizdebsk@redhat.com> - 0.0.7-3
- Fix directory ownership

* Mon Jan  6 2014 Mikolaj Izdebski <mizdebsk@redhat.com> - 0.0.7-2
- Fix a typo in javadoc pkg description
- Install README files

* Mon Jan  6 2014 Mikolaj Izdebski <mizdebsk@redhat.com> - 0.0.7-1
- Initial packaging

