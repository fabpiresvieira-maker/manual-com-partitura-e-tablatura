\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 135\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 \new ChordNames { \set chordChanges = ##f \transpose e d { \chordmode { s4 e2. s a e a e b:7 e2 } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \new Voice = "m" { \transpose e d { \time 3/4 \key e \major \partial 4  b'4 | b'4 gis'8 e''8 dis''8 cis''8 | b'4 gis'4 cis''4 | cis''4 a'8 e''8 dis''8 cis''8 | b'4 b'4 \break b'4 | e''4 e''8 e''8 fis''8 e''8 | dis''4 b'4 cis''4 | b'4 dis''8 b'8 a'8 fis'8 | e'4 e'4 \bar "|." } } }
 \new Lyrics \lyricsto "m" { \override LyricText.font-size = #-0.5 O cra -- vo bri -- gou "com a" ro -- sa de -- bai -- xo "de u" -- ma sa -- ca -- da. O cra -- vo sa -- iu fe -- ri -- do, "e a" ro -- sa des -- pe -- da -- ça -- da. }
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \time 3/4  \partial 4  b'4\2 | b'4\2 gis'8\3 e''8\1 dis''8\2 cis''8\2 | b'4\2 gis'4\3 cis''4\2 | cis''4\2 a'8\3 e''8\1 dis''8\2 cis''8\2 | b'4\2 b'4\2 \break b'4\2 | e''4\1 e''8\1 e''8\1 fis''8\1 e''8\1 | dis''4\2 b'4\2 cis''4\2 | b'4\2 dis''8\2 b'8\2 a'8\3 fis'8\4 | e'4\4 e'4\4 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
 \context { \Score \omit BarNumber } } }
