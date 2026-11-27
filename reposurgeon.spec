Summary:	VCS repository manipulation tool
Name:		reposurgeon
Version:	5.12
Release:	1
License:	BSD
Group:		Development/Tools
Source0:	https://gitlab.com/esr/reposurgeon/-/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	ea4d392f3ad0feccf977127ac62d8bff
# cd %{name}-%{version}
# go mod vendor
# tar cJf ../%{name}-vendor-%{version}.tar.xz vendor
Source1:	%{name}-vendor-%{version}.tar.xz
# Source1-md5:	bf0d2f1d038690f3de36f8c42db62f18
URL:		http://www.catb.org/~esr/reposurgeon/
BuildRequires:	golang >= 1.24
BuildRequires:	rpmbuild(macros) >= 1.647
BuildRequires:	ruby-asciidoctor
BuildRequires:	xz
ExclusiveArch:	%{go_arches}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%undefine	_debugsource_packages

%description
Reposurgeon enables risky operations that version-control systems
don't want to let you do, such as editing past comments and metadata
and removing commits. It works with any version control system that
can export and import git fast-import streams, including git, hg,
fossil, bzr, CVS and RCS. It can also read Subversion dump files
directly and can thus be used to script production of very
high-quality conversions from Subversion to any supported DVCS.

%prep
%setup -q -a1

%build
%{__make} build all \
	HTMLFILES="reposurgeon.html repocutter.html repomapper.html repotool.html repobench.html README.html INSTALL.html NEWS.html" \
	GOFLAGS="-mod=vendor -ldflags=-X=main.version=%{version}"

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	PREFIX=%{_prefix} \
	MANDIR=%{_mandir} \
	DOCDIR=%{_docdir}/%{name}-%{version} \
	HTMLFILES="reposurgeon.html repocutter.html repomapper.html repotool.html repobench.html README.html INSTALL.html NEWS.html" \
	INSTALL="install -p" \
	DESTDIR=$RPM_BUILD_ROOT

install -p reposurgeon-mode.el $RPM_BUILD_ROOT%{_docdir}/%{name}-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{_docdir}/%{name}-%{version}
%attr(755,root,root) %{_bindir}/repobench
%attr(755,root,root) %{_bindir}/repocutter
%attr(755,root,root) %{_bindir}/repomapper
%attr(755,root,root) %{_bindir}/reposurgeon
%attr(755,root,root) %{_bindir}/repotool
%{_mandir}/man1/repobench.1*
%{_mandir}/man1/repocutter.1*
%{_mandir}/man1/repomapper.1*
%{_mandir}/man1/reposurgeon.1*
%{_mandir}/man1/repotool.1*
