\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 135\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 \new ChordNames { \set chordChanges = ##f \transpose e d { \chordmode { s8 e2 s b:7 e s b:7 s e4. } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \new Voice = "m" { \transpose e d { \time 2/4 \key e \major \partial 8  b8 | e'8 e'8 gis'8 gis'8 | b'8 b'8 a'8 gis'8 | fis'8 a'8 gis'8 fis'8 | e'4 \break gis'8 b'8 | a'8 gis'8 fis'8 e'8 | dis'8 b8 a'8 fis'8 | gis'8 e'8 fis'8 dis'8 | e'4 r8 \bar "|." } } }
 \new Lyrics \lyricsto "m" { \override LyricText.font-size = #-0.5 Ci -- ran -- da, ci -- ran -- di -- nha, va -- mos to -- dos ci -- ran -- dar. Va -- mos dar a mei -- a vol -- ta, vol -- "ta e" mei -- a va -- mos dar. }
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \time 2/4  \partial 8  b8\5 | e'8\4 e'8\4 gis'8\3 gis'8\3 | b'8\2 b'8\2 a'8\3 gis'8\3 | fis'8\4 a'8\3 gis'8\3 fis'8\4 | e'4\4 \break gis'8\3 b'8\2 | a'8\3 gis'8\3 fis'8\4 e'8\4 | dis'8\5 b8\5 a'8\3 fis'8\4 | gis'8\3 e'8\4 fis'8\4 dis'8\5 | e'4\4 r8 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
 \context { \Score \omit BarNumber } } }
