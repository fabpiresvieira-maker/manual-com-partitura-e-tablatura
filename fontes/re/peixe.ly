\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 135\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 \new ChordNames { \set chordChanges = ##f \transpose e d { \chordmode { e4 a2 e b:7 e a e b:7 e a e b:7 e a e b:7 e } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \new Voice = "m" { \transpose e d { \time 2/4 \key e \major \partial 4  gis'8 b'8 | b'8 a'8 a'8 cis''8 | cis''8 b'8 gis'8 b'8 | b'8 a'8 fis'8 a'8 | a'8 gis'8 \break gis'8 b'8 | b'8 a'8 a'8 cis''8 | cis''8 b'8 gis'8 b'8 | b'8 a'8 fis'8 gis'8 | e'8 e'8 r8 \break e'16 e'16 | cis''8 dis''8 e''8 dis''8 | cis''8( b'8) r8 e'16 e'16 | cis''8 dis''8 e''8 dis''8 | cis''8( b'8) \break gis'8 b'8 | b'8 a'8 a'8 cis''8 | cis''8 b'8 gis'8 b'8 | b'8 a'8 fis'8 a'8 | a'8 gis'8 r4 \bar "|." } } }
 \new Lyrics \lyricsto "m" { \override LyricText.font-size = #-0.5 Co -- mo po -- "de o" pei -- xe vi -- vo vi -- ver fo -- ra "da á" -- gua fri -- a? Co -- mo po -- "de o" pei -- xe vi -- vo vi -- ver fo -- ra "da á" -- gua fri -- a? Co -- mo po -- de -- rei vi -- ver, co -- mo po -- de -- rei vi -- ver sem a tu -- a, sem a tu -- a, sem a tu -- a com -- pa -- nhi -- a? }
 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \time 2/4  \partial 4  gis'8\3 b'8\2 | b'8\2 a'8\3 a'8\3 cis''8\2 | cis''8\2 b'8\2 gis'8\3 b'8\2 | b'8\2 a'8\3 fis'8\4 a'8\3 | a'8\3 gis'8\3 \break gis'8\3 b'8\2 | b'8\2 a'8\3 a'8\3 cis''8\2 | cis''8\2 b'8\2 gis'8\3 b'8\2 | b'8\2 a'8\3 fis'8\4 gis'8\3 | e'8\4 e'8\4 r8 \break e'16\4 e'16\4 | cis''8\2 dis''8\2 e''8\1 dis''8\2 | cis''8\2 b'8\2 r8 e'16\4 e'16\4 | cis''8\2 dis''8\2 e''8\1 dis''8\2 | cis''8\2 b'8\2 \break gis'8\3 b'8\2 | b'8\2 a'8\3 a'8\3 cis''8\2 | cis''8\2 b'8\2 gis'8\3 b'8\2 | b'8\2 a'8\3 fis'8\4 a'8\3 | a'8\3 gis'8\3 r4 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
 \context { \Score \omit BarNumber } } }
