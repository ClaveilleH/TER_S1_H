\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{rapportClass}[07/11/25 Classe perso pour présentation Beamer]

\LoadClass[11pt]{beamer} % on part de "report"
% \DeclareOptionBeamer{11pt}{\LoadClass[11pt]{beamer}}


% \documentclass[11pt]{}
\usepackage{mybeamer}
\usepackage{hyperref}
\usepackage[normalem]{ulem} % soulignement plus propre

% Quelques réglages de base (optionnels)
\setbeamertemplate{navigation symbols}{} % pas d’icônes de navigation
% \setbeamertemplate{footline}[frame number] % afficher numéro de slide
% \setbeamercolor{frametitle}{fg=accent}


% ========== Custom table of contents ==========




\hypersetup{
  colorlinks=true,
  linkcolor=accent,    % couleur de tes liens (définie dans mybeamer.sty)
  urlcolor=accent2,
}




% ========== Shematic structure ==========
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning,shapes.geometric,fit,calc}



% Fin
\endinput

