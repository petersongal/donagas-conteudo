# Editor dos vídeos reais do Peterson (29/11/2026)

1. `tr.py`: transcreve `wav/*.wav` com faster-whisper small (modelo do npm @skillninja/shortmovie-telop-model-p0..p3, juntar as 4 partes em model.bin).
2. `cut2.py NOME IMG i0 i1 [a-b]`: corte sincronizado (quadros + áudio do mesmo intervalo, hflip), tira pausas pelo volume. `runcuts.sh` tem as escolhas do lote 1. Conferir com `check.py NOME` (nova transcrição).
3. `edit.py NOME`: câmera com zoom por frase, legenda palavra a palavra, gancho no topo, logo, cartão final, trilha + camada dinâmica (`fx.py`) com os itens de `fxspecs.py` ancorados nas palavras (`at('palavra', n)`): ícones 3D (fluentui-emoji, MIT, renderizados com cairosvg), imagens (prêmios e senhora da Chama da Sorte de famagas.com.br/chama/, botijão P13 do site, mascotes da Dona Gás), etiquetas, números grandes, roleta girando, celular do app, câmera em círculo (pip). Efeitos sonoros em `sfx.py`.
4. `sync.py NOME`: voz do mp4 x voz do corte (≤ 40 ms).
Padrão pedido pelo Peterson: um elemento novo a cada 1 a 3 s.

## Qualidade de imagem (03/12/2026)
- cut2.py extrai os quadros da câmera em 1620x2880 quando o bruto é 4K (senão 1080x1920), JPEG na qualidade máxima.
- edit.py faz o zoom recortando dessa imagem maior e reduz para 1080x1920 com LANCZOS (antes ampliava até 18% com BILINEAR, o que amolecia o rosto).
- Saída: libx264 preset slow, CRF 17, máx. 20 Mbps, perfil high, GOP 2 s, AAC 192k (antes veryfast, CRF 21, 8 Mbps).
- Para aproveitar: o Peterson grava no iPhone em 4K 30 qps e manda o arquivo original (nunca pelo WhatsApp, que comprime).
