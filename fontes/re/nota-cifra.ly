\version "2.24.0"
\header { tagline = ##f }
\paper { indent = 13\mm short-indent = 13\mm line-width = 130\mm ragged-right = ##f
  #(define fonts (set-global-fonts #:roman "DejaVu Sans" #:sans "DejaVu Sans")) }
viola = \stringTuning <a d' fis' a' d''>
tw = \once \override TextScript.font-size = #1
\score { <<
 \new ChordNames { \transpose e d { \chordmode { s1*3 e1 a1 b1:7 } } }
 \new Staff \with { instrumentName = \markup \fontsize #-1 "Partitura" } { \clef treble \numericTimeSignature \omit Staff.TimeSignature \transpose e d { \cadenzaOn \key e \major e''1 a''1 b''1 \bar "||" <b e' gis' b' e''>1 <e' a' cis'' e''>1 <b fis' a' b' fis''>1 \bar "|." } }
 \new Lyrics \lyricmode { \override LyricText.font-size = #0 \override LyricText.self-alignment-X = #CENTER "Ré"1 "Sol"1 "Lá"1 }

 \new TabStaff \with { instrumentName = \markup \fontsize #-1 "Tablatura" stringTunings = \viola } { \transpose e d { \cadenzaOn e''1\1 a''1\1 b''1\1 \bar "||" <b\5 e'\4 gis'\3 b'\2 e''\1>1 <e'\4 a'\3 cis''\2 e''\1>1 <b\5 fis'\4 a'\3 b'\2 fis''\1>1 \bar "|." } }
>> \layout { \context { \TabStaff \override TimeSignature.stencil = ##f \override Clef.stencil = ##f \override StaffSymbol.staff-space = #1.6 }
  \context { \Score \omit BarNumber } \context { \Staff \override InstrumentName.self-alignment-X = #RIGHT } } }
