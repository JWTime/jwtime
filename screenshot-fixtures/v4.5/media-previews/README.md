# Anteprime delle catture dimostrative, 18–24 maggio 2026

I tre PNG contengono soltanto le miniature usate nelle catture. Non vengono
distribuiti come parte dell'app. I file originali non sono inclusi.

| Derivato | Provenienza | SHA-256 originale | SHA-256 PNG |
| --- | --- | --- | --- |
| `conversation.png` | [Riquadro «Sono pronto?»](https://wol.jw.org/it/wol/d/r6/lp-i/1102021351), [prima illustrazione del riquadro «Sono pronto per predicare con la congregazione?»](https://wol.jw.org/it/wol/mp/r6/lp-i/lff/2021/2973), 1200 × 1326 | `c8c8190978c65c873b87512402d0ef8c8c76f8854c1fde0e39e6f16b0f1800cd` | `a287e43319eeffa25e3ec44c821d1d7296db300e75a2573e1f0dd7923711d83a` |
| `emergency.png` | [Articolo citato nella guida](https://wol.jw.org/it/wol/d/r6/lp-i/102017165), [articoli per il kit di emergenza](https://wol.jw.org/it/wol/mp/r6/lp-i/g17/2017/333), 900 × 409 | `fa28b94600de7e4ae8836498157d552224c48665a675dda317c97fa847553841` | `9851d62f48af09dc3ec7b8650aedc8d6fd6dde3760170128181e16001d137fbc` |
| `disaster-video.png` | [Video ufficiale](https://www.jw.org/finder?lank=pub-mwbv_202605_1_VIDEO&wtlocale=I), [miniatura senza badge](https://cms-imgp.jw-cdn.org/img/p/mwbv/202605/univ/art/mwbv_univ_202605_wss_01_sm.jpg), 320 × 180 | `0c86846cc006fea4c60eb61a346c55d72d4dce1c9ba2e4f5e5ea696c7419c329` | `41d675db8bfc2f1d301f85136ea8c7faafb0a0d8d38f230477ed7eeac73ea48a` |

La [guida della settimana](https://wol.jw.org/it/wol/d/r6/lp-i/202026163) collega
questi contenuti. I [metadati del video](https://b.jw-cdn.org/apis/mediator/v1/media-items/I/pub-mwbv_202605_1_VIDEO)
danno la durata di 291,583 secondi, mostrata dalla UI come `04:52` nella finestra
Media e `4:52` nel Monitor Web. Il badge non fa parte del derivato.

Per ricostruire un derivato con Pillow 12.2.0, verificare prima l'hash del JPEG
acquisito dalle fonti e applicare questa sequenza. `key` è il nome del derivato
senza estensione, `source` il JPEG e `target` il percorso PNG, entrambi in una
directory di lavoro temporanea validata.

```python
from PIL import Image, ImageFilter, ImageOps

with Image.open(source) as original:
    crop = ImageOps.fit(
        original.convert("RGB"), (255, 144), method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.32 if key == "conversation" else 0.5),
    )
    crop.filter(ImageFilter.GaussianBlur(radius=5)).save(target, format="PNG")
```

Il vasaio, i segnali e i tre cantici restano ricavati dalla cattura storica
`images/manual/it/media-window-v4-1-real.png` secondo `media_preview_asset.py`.
