%global tl_name semesterplannerlua
%global tl_revision 71322

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.2
Release:	%{tl_revision}.1
Summary:	Draw timetables and other organizational matters useful for planning a semester
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/semesterplannerlua
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/semesterplannerlua.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/semesterplannerlua.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/semesterplannerlua.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LaTeX package provides commands to print timetables, lists of
appointments and exams. Also it is possible to draw calendars of
specified ranges (and mark dates which were previously listed). Drawing
the timetable is based on TikZ, which makes it very flexible.

