\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \omit Staff.TimeSignature \transpose e d { \cadenzaOn \key e \major <cis'' e''>1^\markup \fontsize #1 \circle "1" <dis'' fis''>1^\markup \fontsize #1 \circle "2" <e'' gis''>1^\markup \fontsize #1 \circle "3" <fis'' a''>1^\markup \fontsize #1 \circle "4" <gis'' b''>1^\markup \fontsize #1 \circle "5" <a'' cis'''>1^\markup \fontsize #1 \circle "6" <b'' dis'''>1^\markup \fontsize #1 \circle "7" <cis''' e'''>1^\markup \fontsize #1 \circle "8" \bar "|." } }
 \new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "Ré"1 "Mi"1 "Fá#"1 "Sol"1 "Lá"1 "Si"1 "Dó#"1 "Ré"1 }
\new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "Si"1 "Dó#"1 "Ré"1 "Mi"1 "Fá#"1 "Sol"1 "Lá"1 "Si"1 }

 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \cadenzaOn <cis''\2 e''\1>1 <dis''\2 fis''\1>1 <e''\2 gis''\1>1 <fis''\2 a''\1>1 <gis''\2 b''\1>1 <a''\2 cis'''\1>1 <b''\2 dis'''\1>1 <cis'''\2 e'''\1>1 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
