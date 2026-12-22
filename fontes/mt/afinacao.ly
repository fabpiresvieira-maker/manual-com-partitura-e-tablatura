\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <b e' gis' b' e''>
tw = \once \override TextScript.font-size = #1
\score { <<
 
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \omit Staff.TimeSignature \cadenzaOn \key e \major b1^\markup \fontsize #1 "5º par" e'1^\markup \fontsize #1 "4º par" gis'1^\markup \fontsize #1 "3º par" b'1^\markup \fontsize #1 "2º par" e''1^\markup \fontsize #1 "1º par" \bar "|." }
 \new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "Si"1 "Mi"1 "Sol#"1 "Si"1 "Mi"1 }
\new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "B"1 "E"1 "G#"1 "B"1 "E"1 }

 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \cadenzaOn b1\5 e'1\4 gis'1\3 b'1\2 e''1\1 \bar "|." }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
