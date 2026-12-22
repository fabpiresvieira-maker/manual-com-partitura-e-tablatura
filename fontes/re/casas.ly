\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \omit Staff.TimeSignature \transpose e d { \cadenzaOn eis'1^\markup \fontsize #1 \bold "D#" fis'1^\markup \fontsize #1 \bold "E" g'1^\markup \fontsize #1 \bold "F" gis'1^\markup \fontsize #1 \bold "F#" a'1^\markup \fontsize #1 \bold "G" ais'1^\markup \fontsize #1 \bold "G#" b'1^\markup \fontsize #1 \bold "A" bis'1^\markup \fontsize #1 \bold "A#" cis''1^\markup \fontsize #1 \bold "B" d''1^\markup \fontsize #1 \bold "C" dis''1^\markup \fontsize #1 \bold "C#" e''1^\markup \fontsize #1 \bold "D" \bar "|." } }
 
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \cadenzaOn eis'1\4 fis'1\4 g'1\4 gis'1\4 a'1\4 ais'1\4 b'1\4 bis'1\4 cis''1\4 d''1\4 dis''1\4 e''1\4 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
