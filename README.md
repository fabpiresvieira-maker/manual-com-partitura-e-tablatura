# Manual de Viola Caipira para Iniciantes

Manual de Fabio Vieira, com partitura e tablatura, em duas versões. As lições e as posições dos dedos são as mesmas; mudam os nomes das notas e das cifras.

| Afinação | PDF | Texto |
| --- | --- | --- |
| Cebolão em Ré | [PDF](<manuais/Manual de Viola Caipira - Cebolao em Re.pdf>) | [manual-re.md](manuais/manual-re.md) |
| Cebolão em Mi | [PDF](<manuais/Manual de Viola Caipira - Cebolao em Mi.pdf>) | [manual-mi.md](manuais/manual-mi.md) |

## Pastas

- `manuais/`: os PDFs prontos e o texto de cada manual.
- `artes/`: imagens de divulgação. As duas `show-hoje` são da live de 22/12/2026.
- `fontes/mt` (Mi) e `fontes/re` (Ré): partituras e tablaturas em LilyPond (`.ly`).
- `fontes/vi`: desenho da viola e mapas de ritmo. `fontes/ma`: postura e mãos.
- `fontes/diag`: diagramas de acordes. `fontes/cb`: figuras combinadas.
- `fontes/pdf`: monta os PDFs. `fontes/ouvir`: teste de reconhecimento de notas em áudio, experimental.

## Gerar os PDFs

Precisa de Python, Node e Playwright com Chromium.

```
cd fontes/pdf
pip install markdown
mkdir -p f && cd f
npm pack @fontsource/lora@5.3.1 @fontsource/source-sans-3@5.3.2
for t in *.tgz; do mkdir -p "${t%.tgz}"; tar xzf "$t" -C "${t%.tgz}"; done
cd ..
python3 mk.py && node pr.js
```

Os PDFs saem em `fontes/pdf`. O texto vem de `manuais/*.md` e as figuras de `ire` (Ré) e `imi` (Mi), na ordem em que aparecem. O `ev.py` (artes da live) precisa da foto original, que não está aqui.

As três músicas são folclóricas. Fontes das melodias: no fim de cada manual.
