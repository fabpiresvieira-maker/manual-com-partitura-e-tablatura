\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <b e' gis' b' e''>
tw = \once \override TextScript.font-size = #1
\score { <<
 
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \omit Staff.TimeSignature \cadenzaOn f'1^\markup \fontsize #1 \bold "F" fis'1^\markup \fontsize #1 \bold "F#" g'1^\markup \fontsize #1 \bold "G" gis'1^\markup \fontsize #1 \bold "G#" a'1^\markup \fontsize #1 \bold "A" ais'1^\markup \fontsize #1 \bold "A#" b'1^\markup \fontsize #1 \bold "B" c''1^\markup \fontsize #1 \bold "C" cis''1^\markup \fontsize #1 \bold "C#" d''1^\markup \fontsize #1 \bold "D" dis''1^\markup \fontsize #1 \bold "D#" e''1^\markup \fontsize #1 \bold "E" \bar "|." }
 
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \cadenzaOn f'1\4 fis'1\4 g'1\4 gis'1\4 a'1\4 ais'1\4 b'1\4 c''1\4 cis''1\4 d''1\4 dis''1\4 e''1\4 \bar "|." }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
