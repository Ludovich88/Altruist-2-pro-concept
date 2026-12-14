# 06 — Беспроводная связь (Meshtastic)

**Решение:** [ADR-006](../decisions/ADR-006-meshtastic-heltec-lora32-v4.md) —
mesh-нода на готовой плате **Heltec LoRa32 V4** (R2), связка с S31 по UART.

| Параметр | Значение |
|---|---|
| MCU | ESP32-S3R2 (16 MB flash, 2 MB PSRAM) |
| LoRa | SX1262, 863–870 / 902–928 МГц (единый дизайн, SKU по региону) |
| TX мощность | до 28±1 dBm (high-power) |
| Прошивка | Meshtastic официальный `heltec-v4` (≥2.7.20) |
| Антенна | U.FL → наружная SMA |
| Цена | $18.9–22.9 (Heltec; SAW+OLED — $22.9) |

## Интеграция с основной платой

- **S31 ↔ Heltec V4: UART** (3.3 В TTL) — Heltec работает своей Meshtastic-прошивкой,
  обновляется независимо (USB/OTA).
- Питание 5 В от основного DC-DC (узел 04).
- Wi-Fi/BLE для локальной конфигурации — на S31 (на кристалле), независимый канал.
- Телеметрия: S31 → UART → кастомный protobuf-модуль Meshtastic (PM/газы).
- Антенна наружная через U.FL → SMA; ESD и keep-out — при разводке.
- Роль узла в mesh (router/client/repeater) — конфигом прошивки.

## Ссылки

- Heltec LoRa32 V4 (страница и SKU): https://heltec.org/project/wifi-lora-32-v4-r2/
- Meshtastic — Heltec LoRa 32: https://meshtastic.org/docs/hardware/devices/heltec-automation/lora32/
- Meshtastic firmware: https://github.com/meshtastic/firmware
