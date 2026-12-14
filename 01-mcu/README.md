# 01 — Ядро системы (MCU)

**Решение:** [ADR-003](../decisions/ADR-003-mcu-esp32-s31.md) —
**ESP32-S31-WROOM-3** + Ethernet PHY **YT8531DC-CA** (RGMII, 10/100/1000Base-T)
+ гигабитный трансформатор **G24102CE-Z**.

## Почему так

- Один чип закрывает всё ТЗ: Ethernet MAC до 1 Гбит (RGMII) + Wi-Fi 6 2.4 ГГц +
  BT 5.4 + 802.15.4 + USB 2.0 HS. Одна прошивка, один OTA-контур.
- Dual-core RISC-V @320 МГц с SIMD — запас под слияние данных 4 сенсоров и
  edge-AI калибровку.
- Серийное производство с 2026-07.
- Двухчиповые связки P4+C6 / P4+C5 отклонены (SDIO-мост, две прошивки, дефицит
  C5-модулей); S3+W5500 и классический ESP32 исключены (git-история trade-study).

## Ключевые компоненты

| Компонент | Выбор | Примечание |
|---|---|---|
| Модуль | ESP32-S31-WROOM-3 | Wi-Fi 6 + BT 5.4, PSRAM в корпусе |
| PHY | YT8531DC-CA | Motorcomm, QFN-40 5×5, RGMII, LDO 1.1V встроен; JLCPCB C47544379 |
| Магнетика | G24102CE-Z | гигабитный трансформатор → RJ45 |

## Даташиты (datasheets/)

- `esp32-s31_datasheet_en.*` — SoC ESP32-S31
- `esp32-s31-wroom-3_datasheet_en.*` — модуль (используется в проекте)
- YT8531DC-CA: https://en.motor-comm.com/download (Data Sheet / SCH Reference Design)


## Смежные узлы

- 05-ethernet — RGMII-разводка PHY ↔ GMAC, PoE-фронтенд;
- 06-wireless — LoRa/Meshtastic-нода на отдельной плате Heltec LoRa32 V4
  (ESP32-S3R2 + SX1262, официально поддерживается Meshtastic); S31 ↔ Heltec —
  по UART, Meshtastic #10981 на S31 больше не зависимость;
- 04-power — PoE Class 0 (до 12.95 Вт).
