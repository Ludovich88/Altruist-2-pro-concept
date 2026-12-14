# 05 — Ethernet (гигабитный RJ45-порт)

**Решение:** [ADR-005](../decisions/ADR-005-ethernet-rj45-stack.md) — полная линия
1 Гбит: **YT8531DC-CA** (PHY, RGMII) → **G24102CE-Z** (магнетика, PoE-ready) →
**HC-WK88-H16-DB** (RJ45, LED) + ESD на парах.

| Компонент | Детали | JLCPCB | Цена (2026-12) |
|---|---|---|---|
| PHY YT8531DC-CA | Motorcomm, QFN-40 5×5, RGMII, 10/100/1000Base-T, LDO 1.1V встроен | **C47544379** | см. карточку |
| Магнетика G24102CE-Z | Mentech, SMD-24P 18.1×12.2, 1CT:1CT, 350 µH, 1.5 kVrms, PoE+ end/mid-span, 1150 мА, −40…+85 °C | **C2919468** (в стоке) | ~$1.53@1 / $0.88@440 (LCSC) |
| Разъём HC-WK88-H16-DB | Hong Cheng, RJ45 THT right-angle, экранированный, LED зел/жёлт | **C7501824** (в стоке ~15.9k) | $0.19@1 |
| ESD на TX/RX | уличная установка; кандидат USBLC6-класса | — | — |

## Разводка (ключевые требования)

- **RGMII** (12 сигналов + TXC/RXC): YT8531DC-CA ↔ GMAC ESP32-S31; задержки/скос —
  по даташиту PHY (внутренние delay-опции YT8531 уточнить по референс-дизайну).
- **50Ω-дифпары**: PHY ↔ G24102CE-Z ↔ RJ45; минимальная длина, без переходных VIA.
- **PoE**: центральные отводы трансформатора → PD-фронтенд узла 04 (пары 1-2/3-6,
  end-span; mid-span совместимость сохранена магнетикой).
- **LED** разъёма → GPIO S31 (Link/Act).
- **ESD** на TX/RX парах и на экране RJ45 (шунт на шасси через 1 нФ/Y-конд).

## Ссылки

- YT8531DC-CA (Data Sheet / SCH / PCB ref design): https://en.motor-comm.com/download
- G24102CE-Z datasheet (Mentech): https://file.huaqiu.com/web2/M00/92/F4/pYYBAGPzC6CAVqJ1AAUsoqsrUCo639.pdf
- JLCPCB: [C47544379 (YT8531DC-CA)](https://jlcpcb.com/partdetail/Motorcomm-YT8531DCCA/C47544379) ·
  [C2919468 (G24102CE-Z)](https://jlcpcb.com/partdetail/3222283-G24102CEZ/C2919468) ·
  [C7501824 (HC-WK88-H16-DB)](https://jlcpcb.com/partdetail/HongCheng-HC_WK88_H16DB/C7501824)
- ESP-IDF Ethernet API (драйверы PHY): https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/network/esp_eth.html
