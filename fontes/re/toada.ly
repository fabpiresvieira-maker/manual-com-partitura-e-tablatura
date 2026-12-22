\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 \new ChordNames { \transpose e d { \chordmode { e2 a b:7 e } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature  \transpose e d { \time 2/4 \key e \major e'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" e'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" | a'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <cis'' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" a'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <cis'' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" \break | fis'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' fis''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" fis'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' fis''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" | e'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" e'8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "P" <b' e''>8^\markup \fontsize #0 \override #'(font-name . "DejaVu Serif Bold") "I" \bar "|." } }
 \new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 "pum"8 "i"8 }

 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \time 2/4 e'8\4 <b'\2 e''\1>8 e'8\4 <b'\2 e''\1>8 | a'8\3 <cis''\2 e''\1>8 a'8\3 <cis''\2 e''\1>8 | fis'8\4 <b'\2 fis''\1>8 fis'8\4 <b'\2 fis''\1>8 | e'8\4 <b'\2 e''\1>8 e'8\4 <b'\2 e''\1>8 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
