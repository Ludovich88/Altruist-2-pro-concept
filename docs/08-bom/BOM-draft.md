# 08 — BOM (draft, актуализирован 2026-12-14)

> Обновлено 2026-12-14: все решения ADR-003…007 внесены — MCU ESP32-S31 (ADR-003),
> PM-пара SDS011+SPS30 (ADR-004), Ethernet YT8531-стек (ADR-005), Mesh Heltec V4 (ADR-006),
> env 2×SHT40+BME680 (ADR-007), PM-впуск = PCB-нагреватели + радиатор 75 мм (ADR-002 ам.2).
> Цены розничные, 1 шт, сверены 2026-12-14 (раздел 3). Для производства — RFQ:
> Amphenol SGX (MiCS), Sensirion дистрибьюторы, Interlink (SPEC).

## 1. Основной BOM (v1, городская конфигурация)

| # | Позиция | Компонент | Кол-во | Цена, $ | Сумма, $ | Примечание |
|---|---|---|---|---|---|---|
| 1 | MCU | **ESP32-S31-WROOM-3-N16R16V** (узел 01, ADR-003) | 1 | 7.18 (Unikey) / 8.22 (DigiKey, сток 0) | 7.20 | GMAC → RGMII (узел 05); 21 нед lead time у DigiKey — рисковая позиция |
| 2 | PM канал A | **Nova SDS011** (узел 02, ADR-004) | 1 | 24.00 (Tinytronics, в стоке) | 24.00 | UART 9600 8N1, вентилятор ~90 мА |
| 3 | PM канал B | **Sensirion SPS30** (узел 02, ADR-004) | 1 | 39.32 (DigiKey/Mouser, сток 5100) / 23.83 (Future) | 39.32 | SHDLC/I²C, MCERTS, автоочистка |
| 4 | CO + NO₂ | **MiCS-4514** (Amphenol SGX) | 1 | 12.60 (RS UK, £11.88 ex VAT) / 8.54 (DigiKey, сток 1883) | 12.60 | MOX, нагрев 0.13 Вт; single point of supply — риск |
| 5 | O₃ | **SPEC 110-406** (Interlink) | 1 | 20.00 (interlinkelectronics.com, в стоке) | 20.00 | электрохимия, 0 нагрев |
| 6 | SO₂ | SPEC SO₂-HS 110-641 — **DNP в v1, место+AFE разведены** (ADR-001) | 1 | 20.00 (Interlink store, в стоке) | 0.00 (DNP) | опция SO2-CFG |
| 7 | VOC/NOx-репер | **SGP41** (Sensirion) | 1 | 9.26 (DigiKey, сток 3301) / 5.72 (Future) | 9.26 | VOC-index + NOx-index |
| 8 | AFE | **LMP91000** (TI) | 2 | 2.98 (ti.com, SDE/NOPB в стоке) / 3.52 (LCSC C84366) | 6.00 | потенциостат+TIA, I²C 0x48–0x4B |
| 9 | DAC для PWM-нагрева MiCS | **MCP4728** | 1 | 2.50 (DigiKey, сток 3600) | 2.50 | 4-канальный I²C |
| 10 | Ethernet | **YT8531DC-CA** (PHY, RGMII) + **G24102CE-Z** (магнетика PoE+) + **HC-WK88-H16-DB** (RJ45) — узел 05, ADR-005 | 1+1+1 | 1.5+1.5+0.19 (JLCPCB/LCSC) | 3.20 | вся линия в стоке JLCPCB |
| 11 | Env-сенсоры | **2× SHT40** + **BME680** (узел 07, ADR-007) | 2+1 | 1.94+1.94 (DigiKey) + 7.79 (LCSC C125972) | 11.67 | T/RH калибровки PM + давление/VOC |
| 12 | Питание | **WC-PD26C120A** (PoE-PD модуль, узел 04, ADR-008) + обвязка (470 µF, TVS) | 1 | 6.72 (JLCPCB, сток 58) + ~1 | 7.70 | 12 В → OR резерв DC → buck 12→5 В; worst ~7.2 Вт ✓; риск поставки — закупать заранее |
| 13 | Mesh | **Heltec LoRa32 V4 (R2)** — узел 06, ADR-006 | 1 | 19.90–26.90 (heltec.org) | 19.90 | готовая Meshtastic-нода, UART к S31 |
| 14 | PM-впуск | **Al-радиатор 75×20×6** + **2× PCB-нагреватель** (JLC04161H-7628, 5В/12В) + TIM 2 шт + MOSFET AO3400A + NTC + thermal fuse 66 °C — узел 09, ADR-002 ам.2 | 1 | 1.5 + 2×3 + 1 + 0.35 | 9.00 | sandwich «плата–TIM–радиатор–TIM–плата»; Kapton/PTC-нить вычеркнуты |
| 15 | Прочее | LDO, защита (TVS, USBLC6-2SC6), пассивы, разъёмы | 1 | ~12.00 | 12.00 | оценка |
| 16 | PCB | 4 слоя, ENIG (основная плата) | 1 | ~8.00 | 8.00 | оценка |
| | **Итого v1 (городская)** | | | | **≈ 192.65** | запас до €220 ≈ €43 (176.7 € по курсу 1.09) |

> Примечание (2026-12-14): итог вырос с ~$129 (2026-10-14) на ~$62 — три осознанных
> апгрейда: SPS30 вместо PMSA003 (+$27), BME680+второй SHT40 (+$6), Heltec V4 (+$20).
> Ориентир < €220 сохраняется; для производства (RFQ, 100+ шт) оценки упадут на 20–40 %.

## 2. Опции

| Опция | Компонент | Δ BOM | Комментарий |
|---|---|---|---|
| SO2-CFG (индустриальная) | +паяный SPEC SO₂-HS 110-641 | +20.00 | + LMP91000 (3-й канал AFE, +$3) → итог ~$215 (у цели €220 — впритык) |
| Референс-уровень газов | Alphasense NO2-B43F + OX-B431 + CO-B4 | +100–120 | только сенсоры; +3×LMP91000 (~$9) |
| Heltec V4 вариант R8 / OLED+SAW | WiFi LoRa 32 V4.3 R8 / с SAW | +7.00 | heltec.org $26.90 за полный вариант |

## 3. Цены-факты (2026-12-14, розница 1 шт)

| Компонент | Источник | Цена | Наличие |
|---|---|---|---|
| ESP32-S31-WROOM-3-N16R16V | Unikey (Findchips) / DigiKey | $7.18 / $8.22 | Unikey 649 шт; **DigiKey 0, поставка 21.12.2026, lead 21 нед** |
| SDS011 | Tinytronics (NL) | €24.00 | In Stock, 50+ |
| SPS30 | DigiKey / Mouser / Future | $39.32 / $39.32 / $23.83 | In Stock 5100+ (DigiKey) |
| MiCS-4514 | RS UK / DigiKey | £11.88 ex VAT / $8.54 | RS In Stock +247 к 20.04.2026; DigiKey 1883 шт |
| SPEC 110-406 (O₃) | Interlink / Vigorcomp | $20.00 | In Stock (магазин Interlink открыт) |
| SPEC SO₂-HS 110-641 | Interlink store | $20.00 | In Stock (**дешевле бывших $25 у Mouser**) |
| SGP41 | DigiKey / Future | $9.26 / $5.72 | In Stock 3301+ |
| LMP91000 | TI / LCSC C84366 | $2.98 / $3.52 | In Stock (SDE/NOPB у TI) |
| MCP4728 | DigiKey | $2.50 | In Stock 3600+ |
| SHT40-AD1B-R2 | DigiKey | $1.94 | In Stock 37.8k |
| BME680 | LCSC C125972 | $7.79 | In Stock |
| YT8531DC-CA | JLCPCB/LCSC C47544379 | ~$1.5 | в стоке (ADR-005) |
| G24102CE-Z | JLCPCB C2919468 | ~$1.5 | в стоке (ADR-005) |
| HC-WK88-H16-DB | JLCPCB C7501824 | $0.19 | в стоке ~15.9k (ADR-005) |
| WC-PD26C120A | JLCPCB/LCSC C7543792 | $6.72 (JLCPCB) / $6.78 (LCSC) | **JLCPCB сток 58 шт (Extended); LCSC ~60–62**; объём — RFQ Winchen (alan@winchenpower.com, ADR-008) |
| Heltec LoRa32 V4 (R2) | heltec.org | $19.90–26.90 | In Stock (R2 и R8 доступны) |
| MiCS-6814 | RS | ~£18–20 | In Stock (не берём) |
| MiCS-2614 | TME | 16.39 € | Out of stock (не берём) |

## 4. Открытые вопросы к следующей итерации BOM

1. **ESP32-S31-WROOM-3 — главный риск поставки**: DigiKey сток 0 (поставка 21.12.2026,
   lead 21 нед); Unikey 649 шт. Quote LCSC/Mouser; рассмотреть N8R16V-вариант ($6.72,
   8 MB flash — хватит для прошивки).
2. **Quote Amphenol SGX** на MiCS-4514: 100 / 1k / 10k шт (single point of supply —
   риск поставки; DigiKey-сток 1883 шт ослабляет).
3. **Quote Interlink** (SPEC) на 110-406 + 110-641: 100 / 1k шт — магазин открыт,
   цены снизились до $20.
4. SDS011/SPS30: quote у производителя (Nova Fitness) / Sensirion дистрибьюторы
   для 100/1k (SPS30 у Future уже $23.8@100k — серийная цена сильно ниже розницы).
5. ~~PoE PD + DC-DC — финализировать в узле 04 (TPS2375-класс vs интегральный).~~ —
   решено: ADR-008, модуль WC-PD26C120A ($6.72). Осталось: RFQ Winchen на
   100/1k шт (склад JLCPCB 58 шт — закупать заранее), surge-защита PoE-входа.
6. Термопрокладка TIM (2 шт на узел 09) — конкретная позиция не выбрана (~$0.5/шт).

## 5. Что исключено из BOM (история в git)

- PMSA003 / PMS5003 — заменены на SPS30 (ADR-004).
- IP101GRI / CH182D / W5500 — RMII/SPI-пути не нужны при RGMII-гигабите (ADR-005).
- BMP390 — давление закрыл BME680 (ADR-007).
- PI/Kapton film heater, PTC-нить, ACR-труба — заменены на PCB-нагреватели (ADR-002 ам.2).
- EoRa-S3 / отдельный LoRa-модуль — заменены на готовую Heltec V4 (ADR-006).
