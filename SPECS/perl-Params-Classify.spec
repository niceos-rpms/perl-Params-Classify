# RU: Опциональные тесты (pod).
# EN: Optional tests (pod).
%bcond_without optional_tests

Name:           perl-Params-Classify
Version:        0.015
Release:        1%{?dist}
Summary:        Argument type classification
Summary(ru):    Классификация типов аргументов

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Params-Classify
Source0:        https://cpan.metacpan.org/modules/by-module/Params/Params-Classify-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(Devel::CallChecker) >= 0.003
BuildRequires:  perl(ExtUtils::CBuilder) >= 0.15
BuildRequires:  perl(ExtUtils::ParseXS) >= 3.30
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(Test::More)

%if %{with optional_tests}
BuildRequires:  perl(Test::Pod)
BuildRequires:  perl(Test::Pod::Coverage)
%endif

Requires:       perl(Devel::CallChecker) >= 0.003
Requires:       perl(Scalar::Util) >= 1.01
Requires:       perl(XSLoader)

%{?perl_default_filter}

%description
This module provides various type-testing functions intended for code that
needs to behave differently depending on the types of its arguments.

%description -l ru
Модуль предоставляет набор функций для проверки типов данных. Он полезен для кода,
которому важно различать типы аргументов и вести себя по-разному в зависимости от них.

%prep
%autosetup -n Params-Classify-%{version}

%build
%{__perl} Build.PL --installdirs=vendor --optimize="%{optflags}"
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
./Build test

%files -f %{name}.files
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.015-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
