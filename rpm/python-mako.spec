Name:       python3-mako
Summary:    Mako template library for Python 3
Version:    1.3.12
Release:    1
License:    MIT
URL:        https://github.com/sailfishos/python-mako
Source0:    %{name}-%{version}.tar.bz2
BuildArch:      noarch
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
Requires:       python3-markupsafe

%description
Mako is a template library written in Python. It provides a non-XML
syntax which compiles into Python modules for performance. Mako's
syntax and API borrows from Django templates, Cheetah, Myghty, and
Genshi. Conceptually, Mako is an embedded Python (i.e. Python Server
Page) language, which refines the ideas of componentized layout and
inheritance, while maintaining close ties to Python calling and
scoping semantics.

%prep
%setup -q -n %{name}-%{version}/mako

%build
%py3_build

%install
%py3_install

%files
%license LICENSE
%doc CHANGES README.rst examples
%{_bindir}/mako-render
%{python3_sitelib}/*
